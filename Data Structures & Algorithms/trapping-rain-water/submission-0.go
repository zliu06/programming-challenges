func trap(height []int) int {
	prefix := make([]int, len(height))
	suffix := make([]int, len(height))

	lmax := 0
	for i, h := range height {
		prefix[i] = lmax
		lmax = max(lmax, h)
	}

	rmax := 0
	for i := len(height)-1; i>=0; i-- {
		suffix[i] = rmax
		rmax = max(rmax, height[i])
	}

	sum := 0
	for i, h := range height {
		wall := min(prefix[i], suffix[i])
		sum += max(0, wall - h)
	}

	return sum
}
