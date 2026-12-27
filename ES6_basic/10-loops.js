export default function appendToEachArrayValue(array, appendString) {
  const values = array;
  for (const [index, value] of values.entries()) {
    values[index] = appendString + value;
  }

  return values;
}
