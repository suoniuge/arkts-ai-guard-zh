// Common ArkTS mistake patterns and safer rewrites.
// The invalid examples are commented out so this file can be read as reference material.

interface Profile {
  id: number;
  name: string;
  nickname?: string;
}

// Bad: untyped object literal and dynamic field growth.
// let profile = {};
// profile.id = 1;
// profile.name = 'Ada';

// Better: define the shape first.
let profile: Profile = {
  id: 1,
  name: 'Ada'
};
profile.nickname = 'coder';

// Bad: dynamic dictionary with an object index signature habit.
// let scores: { [key: string]: number } = {};
// scores['math'] = 96;

// Better: Map is explicit about dynamic keys.
let scores: Map<string, number> = new Map<string, number>();
scores.set('math', 96);
let mathScore: number | undefined = scores.get('math');

// Bad: function expression and implicit return type.
// let trimName = function (name) {
//   return name.trim();
// };

// Better: typed arrow function.
let trimName: (name: string) => string = (name: string): string => {
  return name.trim();
};

// Bad: throwing a string.
// throw 'failed';

// Better: throw Error.
function fail(message: string): never {
  throw new Error(message);
}

@Entry
@Component
struct ExamplePage {
  @State title: string = 'ArkTS';

  build() {
    Column() {
      Text(this.title)
        .fontSize(24)
      Button('Normalize')
        .onClick((): void => {
          this.title = trimName(' ArkTS Guard ');
        })
    }
    .width('100%')
    .height('100%')
  }
}

