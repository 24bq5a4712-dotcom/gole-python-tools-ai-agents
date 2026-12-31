import { fromGolePUA, golePairs, toGole } from "@gole-number-system/gole-core";

function fail(message) {
  process.stderr.write(String(message));
  process.exit(2);
}

const [command, ...args] = process.argv.slice(2);

try {
  switch (command) {
    case "decimal-to-gole":
      process.stdout.write(toGole(args.join(" ")));
      break;
    case "gole-to-padded":
      process.stdout.write(fromGolePUA(args.join(" ")));
      break;
    case "pairs":
      process.stdout.write(JSON.stringify(golePairs(args.join(" "))));
      break;
    default:
      fail(`Unknown bridge command: ${command}`);
  }
} catch (error) {
  fail(error instanceof Error ? error.message : String(error));
}
