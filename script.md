# Limits and Continuity: Narration Script

**Name:** Satya Prakash · **URN:** E25B070545 · **Batch:** Hopper · **Lab:** Debugger

**Learning objective:** By the end of this video, the viewer will be able to explain the difference between the limit of f(x) as x → a and the value f(a), and use the three-condition test to decide whether a function is continuous at a point.

The video is 5:59 long and has no audio. Each paragraph below matches one on-screen step, and the video pauses for as long as it takes to read the paragraph aloud at a normal pace, so you can record the voice-over straight over the video. Start times are shown for each scene.

## Scene 1: Hook / Context (starts 0:00)

*On screen:* Title card, then the 0/0 puzzle and the graph with a hole at x = 2.

Hello! I am Satya Prakash, URN E25B070545, from batch Hopper, lab Debugger. In this video, we explore limits and continuity.

Let's start with a puzzle. Consider the function f of x equals x squared minus 4, divided by x minus 2.

What is f of 2? Plug it in: the top becomes 4 minus 4, which is zero, and the bottom becomes 2 minus 2, also zero. Zero over zero is undefined. So f of 2 does not exist.

And yet, when we draw the graph, it looks like an ordinary straight line, with a single missing point, a hole, at x equals 2. The function clearly seems to be heading somewhere. Where? And does it matter that the point itself is missing? Answering this is exactly what limits and continuity are about.

## Scene 2: Concept Introduction (starts 0:51)

*On screen:* Limit notation, epsilon-delta definition, the three conditions for continuity, learning goal.

First, notation. f is a function, a is the input point we approach, and L is a real number. We write: the limit as x approaches a of f of x equals L.

In words: as x gets closer and closer to a, from both sides, but never actually equal to a, the outputs f of x get as close as we like to L.

Precisely: for every epsilon greater than zero, there is a delta greater than zero, such that whenever x is within delta of a, but not equal to a, f of x is within epsilon of L.

Notice the condition x not equal to a. The limit only looks at the neighbourhood of a. It completely ignores what happens exactly at a.

Continuity is where the two meet. f is continuous at a when three conditions hold. One: f of a is defined. Two: the limit as x approaches a exists. Three: the limit equals f of a.

Our goal: by the end of this video, you will be able to tell the difference between a limit and a function value, and use this three step test to check continuity.

## Scene 3: Visual Intuition (starts 2:05)

*On screen:* Points walk toward the hole from both sides; table of values; shrinking epsilon band and delta window.

Back to our function with the hole at x equals 2. Let's walk towards the hole from the left. At x equals 1.9, f is 3.9. At 1.99, f is 3.99. At 1.999, f is 3.999.

Now from the right. At 2.1, f is 4.1. At 2.01, 4.01. At 2.001, 4.001.

From both sides, the outputs close in on the same height: 4. So the limit as x approaches 2 is 4, even though f of 2 itself is undefined.

Here is the epsilon delta idea in pictures. The yellow band is a tolerance of epsilon around 4. The green window is a delta neighbourhood around 2. Inside the green window, the graph stays inside the yellow band.

Make the band thinner, and we can still shrink the window to keep the graph inside. Because this works for every epsilon, no matter how small, the limit is truly 4.

## Scene 4: Worked Example (starts 3:06)

*On screen:* Piecewise f with f(2) = 1; three-step test with a checklist.

Now a worked example. Define f of x as x squared minus 4 over x minus 2 when x is not 2, and f of 2 equals 1. Is f continuous at x equals 2? Let's apply the three step test.

Step one. Is f of 2 defined? Yes. By the second rule, f of 2 equals 1.

Step two. Does the limit exist? For x not equal to 2, factor the numerator: x squared minus 4 is x minus 2 times x plus 2. Since x is not 2, x minus 2 is not zero, so we may cancel it. That leaves x plus 2.

As x approaches 2 from the left, x plus 2 approaches 4. From the right, it also approaches 4. The left and right limits agree, so the limit exists and equals 4.

Step three. Compare. The limit is 4, but f of 2 is 1. Four is not equal to one, so the third condition fails. f is not continuous at x equals 2.

Notice how the cancellation step needed x not equal to 2. That is exactly the limit's rule of ignoring the point itself.

## Scene 5: Interpretation (starts 4:21)

*On screen:* Limit = height of the hole, f(2) = the dot; fixing the gap; removable, jump and infinite discontinuities.

What do these numbers mean on the graph? The limit, 4, is the height of the hole: where the curve is heading. The value f of 2 equals 1 is where the point actually sits.

The discontinuity is this gap between where the graph is going and where the point is. To fix it, redefine f of 2 to be 4. The point moves up, fills the hole, and now the limit equals the function value. The function becomes continuous, and you can trace the graph without lifting your pencil.

This is called a removable discontinuity, because one value fixes it. Other discontinuities cannot be fixed this way. In a jump discontinuity, the left and right limits are different, so the limit does not exist. In an infinite discontinuity, like one over x at zero, the function grows without bound.

In every case, the test is the same: check f of a, check the limit, and compare.

## Scene 6: Summary & Credits (starts 5:23)

*On screen:* Three takeaways, references, AI disclosure, closing frame.

Let's recap three key takeaways. One: a limit describes where f of x is heading as x approaches a, not the value at a. Two: a limit exists only when the left and right limits agree. Three: f is continuous at a exactly when f of a is defined, the limit exists, and the two are equal.

Thanks for watching! References, credits and the AI disclosure are on screen.

## Math check

- (x² − 4)/(x − 2) = (x − 2)(x + 2)/(x − 2) = x + 2 for x ≠ 2.
- Table: 1.9 → 3.9, 1.99 → 3.99, 1.999 → 3.999; 2.1 → 4.1, 2.01 → 4.01, 2.001 → 4.001 (f(x) = x + 2).
- Epsilon-delta: |f(x) − 4| = |x − 2|, so δ = ε works.
- Worked example: f(2) = 1 and the limit is 4. Since 4 ≠ 1, f is not continuous at 2 (a removable discontinuity).
- Jump example: x + 1 for x < 1 and x + 3 for x ≥ 1. The left limit is 2 and the right limit is 4.
