// SM-02 §2. Coordinates in radians, result in the radius unit.
import { finite, nonnegative } from './numeric.mjs'

export function greatCircleDistance(first, second, radius) {
  const lat1 = finite(first.latitude, 'first latitude')
  const lat2 = finite(second.latitude, 'second latitude')
  const lon1 = finite(first.longitude, 'first longitude')
  const lon2 = finite(second.longitude, 'second longitude')
  nonnegative(radius, 'radius')
  if (Math.abs(lat1) > Math.PI / 2 || Math.abs(lat2) > Math.PI / 2 ||
      Math.abs(lon1) > Math.PI || Math.abs(lon2) > Math.PI) {
    throw new RangeError('coordinates must be valid radians')
  }
  const a = Math.sin((lat2 - lat1) / 2) ** 2 +
    Math.cos(lat1) * Math.cos(lat2) * Math.sin((lon2 - lon1) / 2) ** 2
  return finite(radius * (2 * Math.asin(Math.sqrt(Math.min(1, Math.max(0, a))))), 'distance')
}
