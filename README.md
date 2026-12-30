<div align="center">

<a href="https://shivani-sreejith-work.github.io/curavista/"><img src="art/banner.svg" width="100%" alt="Shivani Sreejith, AI/ML and Data Science Engineer. Each glowing line is one state's flu winter, from real CDC data."></a>

<a href="https://shivani-sreejith-work.github.io/curavista/"><img src="art/go-demo.svg" width="197" alt="Live demo"></a>
<a href="https://github.com/shivani-sreejith-work/curavista"><img src="art/go-code.svg" width="197" alt="Read the code"></a>
<a href="art/winter.stl"><img src="art/go-3d.svg" width="197" alt="Turn it in 3D"></a>

<a href="https://github.com/shivani-sreejith-work/curavista"><img src="art/about.svg" width="498" alt="I build models that see the week ahead. Forecasting, machine learning and full web apps."></a>
<a href="https://github.com/shivani-sreejith-work/curavista/tree/main/step1_collect_clean"><img src="art/data.svg" width="340" alt="17,270 weekly hospital reports from the CDC, cleaned and tested"></a>
<a href="https://shivani-sreejith-work.github.io/curavista/"><img src="art/curavista.svg" width="842" alt="Curavista: see which weeks a hospital will be short of staff, and fix them before they come. Open the live demo."></a>
<a href="https://github.com/shivani-sreejith-work/curavista/tree/main/step3_models/3a_forecast"><img src="art/race.svg" width="498" alt="Seven forecasts raced. LightGBM won with an average miss of 1.67 percentage points, against 1.95 for guessing that nothing changes."></a>
<a href="https://github.com/shivani-sreejith-work/curavista/blob/main/step5_back_end/test_api.py"><img src="art/tests.svg" width="340" alt="55 tests. Some of them try to break in and read another hospital's rows. They can't."></a>

### Your turn

<a href="https://shivani-sreejith-work.github.io/curavista/"><img src="art/game.svg" width="842" alt="Texas, 14 February 2026: 75.8 percent of hospital beds are in use. What happens in the next four weeks?"></a>

**Four weeks later, are the hospitals fuller or emptier? Pick one.**

</div>

<details>
<summary><b>Fuller.</b> It's still winter.</summary>
<br>

Not this time. The wave was already on its way out, and the model saw it coming, though it fell even further than the model said.

<a href="https://shivani-sreejith-work.github.io/curavista/"><img src="art/game-answer.svg" width="842" alt="It got emptier. The model said 74.5 percent of beds, and it really was 72.6 percent."></a>
</details>

<details>
<summary><b>About the same.</b> Nothing changes that fast.</summary>
<br>

Close, and hard to beat: "nothing changes" is the guess every model has to do better than. Here, LightGBM did.

<a href="https://shivani-sreejith-work.github.io/curavista/"><img src="art/game-answer.svg" width="842" alt="It got emptier. The model said 74.5 percent of beds, and it really was 72.6 percent."></a>
</details>

<details>
<summary><b>Emptier.</b> The wave is over.</summary>
<br>

You got it, and so did the model. It called the direction, but not how far it would fall.

<a href="https://shivani-sreejith-work.github.io/curavista/"><img src="art/game-answer.svg" width="842" alt="It got emptier. The model said 74.5 percent of beds, and it really was 72.6 percent."></a>
</details>

<details>
<summary><b>Now hold the winter in your hands.</b> The banner as a 3D model: drag to turn it, scroll to zoom.</summary>
<br>

Left to right is November to April. Front to back are the states, two in each row. The height is flu. You can also [open it on its own page](art/winter.stl).

```stl
solid winter
facet normal 0.00 -0.24 0.97
outer loop
vertex 0 0 7
vertex 5 0 7
vertex 5 4 8
endloop
endfacet
facet normal 0.00 -0.24 0.97
outer loop
vertex 0 0 7
vertex 5 4 8
vertex 0 4 8
endloop
endfacet
facet normal 0.00 -0.24 0.97
outer loop
vertex 5 0 7
vertex 10 0 7
vertex 10 4 8
endloop
endfacet
facet normal 0.00 -0.24 0.97
outer loop
vertex 5 0 7
vertex 10 4 8
vertex 5 4 8
endloop
endfacet
facet normal -0.36 0.23 0.90
outer loop
vertex 10 0 7
vertex 15 0 9
vertex 15 4 8
endloop
endfacet
facet normal 0.00 -0.24 0.97
outer loop
vertex 10 0 7
vertex 15 4 8
vertex 10 4 8
endloop
endfacet
facet normal 0.00 0.00 1.00
outer loop
vertex 15 0 9
vertex 20 0 9
vertex 20 4 9
endloop
endfacet
facet normal -0.19 0.24 0.95
outer loop
vertex 15 0 9
vertex 20 4 9
vertex 15 4 8
endloop
endfacet
facet normal 0.00 0.00 1.00
outer loop
vertex 20 0 9
vertex 25 0 9
vertex 25 4 9
endloop
endfacet
facet normal 0.00 0.00 1.00
outer loop
vertex 20 0 9
vertex 25 4 9
vertex 20 4 9
endloop
endfacet
facet normal -0.18 -0.44 0.88
outer loop
vertex 25 0 9
vertex 30 0 10
vertex 30 4 12
endloop
endfacet
facet normal -0.51 0.00 0.86
outer loop
vertex 25 0 9
vertex 30 4 12
vertex 25 4 9
endloop
endfacet
facet normal -0.43 -0.54 0.72
outer loop
vertex 30 0 10
vertex 35 0 13
vertex 35 4 16
endloop
endfacet
facet normal -0.58 -0.36 0.73
outer loop
vertex 30 0 10
vertex 35 4 16
vertex 30 4 12
endloop
endfacet
facet normal -0.82 -0.41 0.41
outer loop
vertex 35 0 13
vertex 40 0 23
vertex 40 4 27
endloop
endfacet
facet normal -0.87 -0.30 0.40
outer loop
vertex 35 0 13
vertex 40 4 27
vertex 35 4 16
endloop
endfacet
facet normal -0.54 -0.51 0.67
outer loop
vertex 40 0 23
vertex 45 0 27
vertex 45 4 30
endloop
endfacet
facet normal -0.39 -0.65 0.65
outer loop
vertex 40 0 23
vertex 45 4 30
vertex 40 4 27
endloop
endfacet
facet normal 0.61 -0.66 0.44
outer loop
vertex 45 0 27
vertex 50 0 20
vertex 50 4 26
endloop
endfacet
facet normal 0.54 -0.51 0.67
outer loop
vertex 45 0 27
vertex 50 4 26
vertex 45 4 30
endloop
endfacet
facet normal 0.19 -0.85 0.49
outer loop
vertex 50 0 20
vertex 55 0 18
vertex 55 4 25
endloop
endfacet
facet normal 0.11 -0.83 0.55
outer loop
vertex 50 0 20
vertex 55 4 25
vertex 50 4 26
endloop
endfacet
facet normal -0.32 -0.79 0.53
outer loop
vertex 55 0 18
vertex 60 0 21
vertex 60 4 27
endloop
endfacet
facet normal -0.19 -0.85 0.49
outer loop
vertex 55 0 18
vertex 60 4 27
vertex 55 4 25
endloop
endfacet
facet normal -0.87 -0.12 0.48
outer loop
vertex 60 0 21
vertex 65 0 30
vertex 65 4 31
endloop
endfacet
facet normal -0.41 -0.76 0.51
outer loop
vertex 60 0 21
vertex 65 4 31
vertex 60 4 27
endloop
endfacet
facet normal -0.78 0.28 0.56
outer loop
vertex 65 0 30
vertex 70 0 37
vertex 70 4 35
endloop
endfacet
facet normal -0.61 -0.19 0.77
outer loop
vertex 65 0 30
vertex 70 4 35
vertex 65 4 31
endloop
endfacet
facet normal 0.24 -0.76 0.61
outer loop
vertex 70 0 37
vertex 75 0 35
vertex 75 4 40
endloop
endfacet
facet normal -0.67 0.33 0.67
outer loop
vertex 70 0 37
vertex 75 4 40
vertex 70 4 35
endloop
endfacet
facet normal 0.70 -0.17 0.70
outer loop
vertex 75 0 35
vertex 80 0 30
vertex 80 4 31
endloop
endfacet
facet normal 0.75 -0.52 0.42
outer loop
vertex 75 0 35
vertex 80 4 31
vertex 75 4 40
endloop
endfacet
facet normal 0.78 -0.28 0.56
outer loop
vertex 80 0 30
vertex 85 0 23
vertex 85 4 25
endloop
endfacet
facet normal 0.76 -0.16 0.63
outer loop
vertex 80 0 30
vertex 85 4 25
vertex 80 4 31
endloop
endfacet
facet normal 0.50 -0.21 0.84
outer loop
vertex 85 0 23
vertex 90 0 20
vertex 90 4 21
endloop
endfacet
facet normal 0.58 -0.36 0.73
outer loop
vertex 85 0 23
vertex 90 4 21
vertex 85 4 25
endloop
endfacet
facet normal 0.51 0.00 0.86
outer loop
vertex 90 0 20
vertex 95 0 17
vertex 95 4 17
endloop
endfacet
facet normal 0.61 -0.19 0.77
outer loop
vertex 90 0 20
vertex 95 4 17
vertex 90 4 21
endloop
endfacet
facet normal 0.58 -0.36 0.73
outer loop
vertex 95 0 17
vertex 100 0 13
vertex 100 4 15
endloop
endfacet
facet normal 0.37 0.00 0.93
outer loop
vertex 95 0 17
vertex 100 4 15
vertex 95 4 17
endloop
endfacet
facet normal 0.19 0.24 0.95
outer loop
vertex 100 0 13
vertex 105 0 12
vertex 105 4 11
endloop
endfacet
facet normal 0.58 -0.36 0.73
outer loop
vertex 100 0 13
vertex 105 4 11
vertex 100 4 15
endloop
endfacet
facet normal 0.47 -0.39 0.79
outer loop
vertex 105 0 12
vertex 110 0 9
vertex 110 4 11
endloop
endfacet
facet normal 0.00 0.24 0.97
outer loop
vertex 105 0 12
vertex 110 4 11
vertex 105 4 11
endloop
endfacet
facet normal 0.00 0.45 0.89
outer loop
vertex 0 4 8
vertex 5 4 8
vertex 5 8 6
endloop
endfacet
facet normal 0.00 0.45 0.89
outer loop
vertex 0 4 8
vertex 5 8 6
vertex 0 8 6
endloop
endfacet
facet normal 0.00 0.45 0.89
outer loop
vertex 5 4 8
vertex 10 4 8
vertex 10 8 6
endloop
endfacet
facet normal 0.00 0.45 0.89
outer loop
vertex 5 4 8
vertex 10 8 6
vertex 5 8 6
endloop
endfacet
facet normal 0.00 0.24 0.97
outer loop
vertex 10 4 8
vertex 15 4 8
vertex 15 8 7
endloop
endfacet
facet normal -0.18 0.44 0.88
outer loop
vertex 10 4 8
vertex 15 8 7
vertex 10 8 6
endloop
endfacet
facet normal -0.18 0.44 0.88
outer loop
vertex 15 4 8
vertex 20 4 9
vertex 20 8 7
endloop
endfacet
facet normal 0.00 0.24 0.97
outer loop
vertex 15 4 8
vertex 20 8 7
vertex 15 8 7
endloop
endfacet
facet normal 0.00 0.24 0.97
outer loop
vertex 20 4 9
vertex 25 4 9
vertex 25 8 8
endloop
endfacet
facet normal -0.18 0.44 0.88
outer loop
vertex 20 4 9
vertex 25 8 8
vertex 20 8 7
endloop
endfacet
facet normal -0.47 0.39 0.79
outer loop
vertex 25 4 9
vertex 30 4 12
vertex 30 8 10
endloop
endfacet
facet normal -0.36 0.23 0.90
outer loop
vertex 25 4 9
vertex 30 8 10
vertex 25 8 8
endloop
endfacet
facet normal -0.61 0.19 0.77
outer loop
vertex 30 4 12
vertex 35 4 16
vertex 35 8 15
endloop
endfacet
facet normal -0.67 0.33 0.67
outer loop
vertex 30 4 12
vertex 35 8 15
vertex 30 8 10
endloop
endfacet
facet normal -0.87 -0.30 0.40
outer loop
vertex 35 4 16
vertex 40 4 27
vertex 40 8 30
endloop
endfacet
facet normal -0.95 0.08 0.32
outer loop
vertex 35 4 16
vertex 40 8 30
vertex 35 8 15
endloop
endfacet
facet normal -0.22 -0.91 0.36
outer loop
vertex 40 4 27
vertex 45 4 30
vertex 45 8 40
endloop
endfacet
facet normal -0.85 -0.32 0.42
outer loop
vertex 40 4 27
vertex 45 8 40
vertex 40 8 30
endloop
endfacet
facet normal 0.45 -0.70 0.56
outer loop
vertex 45 4 30
vertex 50 4 26
vertex 50 8 31
endloop
endfacet
facet normal 0.56 -0.77 0.31
outer loop
vertex 45 4 30
vertex 50 8 31
vertex 45 8 40
endloop
endfacet
facet normal 0.11 -0.83 0.55
outer loop
vertex 50 4 26
vertex 55 4 25
vertex 55 8 31
endloop
endfacet
facet normal 0.00 -0.78 0.62
outer loop
vertex 50 4 26
vertex 55 8 31
vertex 50 8 31
endloop
endfacet
facet normal -0.30 -0.57 0.76
outer loop
vertex 55 4 25
vertex 60 4 27
vertex 60 8 30
endloop
endfacet
facet normal 0.11 -0.83 0.55
outer loop
vertex 55 4 25
vertex 60 8 30
vertex 55 8 31
endloop
endfacet
facet normal -0.61 -0.19 0.77
outer loop
vertex 60 4 27
vertex 65 4 31
vertex 65 8 32
endloop
endfacet
facet normal -0.30 -0.57 0.76
outer loop
vertex 60 4 27
vertex 65 8 32
vertex 60 8 30
endloop
endfacet
facet normal -0.31 0.87 0.39
outer loop
vertex 65 4 31
vertex 70 4 35
vertex 70 8 26
endloop
endfacet
facet normal 0.76 -0.16 0.63
outer loop
vertex 65 4 31
vertex 70 8 26
vertex 65 8 32
endloop
endfacet
facet normal -0.22 0.95 0.22
outer loop
vertex 70 4 35
vertex 75 4 40
vertex 75 8 23
endloop
endfacet
facet normal 0.24 0.89 0.39
outer loop
vertex 70 4 35
vertex 75 8 23
vertex 70 8 26
endloop
endfacet
facet normal 0.75 0.52 0.42
outer loop
vertex 75 4 40
vertex 80 4 31
vertex 80 8 26
endloop
endfacet
facet normal -0.14 0.96 0.23
outer loop
vertex 75 4 40
vertex 80 8 26
vertex 75 8 23
endloop
endfacet
facet normal 0.76 0.16 0.63
outer loop
vertex 80 4 31
vertex 85 4 25
vertex 85 8 24
endloop
endfacet
facet normal 0.24 0.76 0.61
outer loop
vertex 80 4 31
vertex 85 8 24
vertex 80 8 26
endloop
endfacet
facet normal 0.61 0.19 0.77
outer loop
vertex 85 4 25
vertex 90 4 21
vertex 90 8 20
endloop
endfacet
facet normal 0.61 0.19 0.77
outer loop
vertex 85 4 25
vertex 90 8 20
vertex 85 8 24
endloop
endfacet
facet normal 0.62 0.00 0.78
outer loop
vertex 90 4 21
vertex 95 4 17
vertex 95 8 17
endloop
endfacet
facet normal 0.50 0.21 0.84
outer loop
vertex 90 4 21
vertex 95 8 17
vertex 90 8 20
endloop
endfacet
facet normal 0.37 0.00 0.93
outer loop
vertex 95 4 17
vertex 100 4 15
vertex 100 8 15
endloop
endfacet
facet normal 0.37 0.00 0.93
outer loop
vertex 95 4 17
vertex 100 8 15
vertex 95 8 17
endloop
endfacet
facet normal 0.61 0.19 0.77
outer loop
vertex 100 4 15
vertex 105 4 11
vertex 105 8 10
endloop
endfacet
facet normal 0.71 0.00 0.71
outer loop
vertex 100 4 15
vertex 105 8 10
vertex 100 8 15
endloop
endfacet
facet normal 0.00 0.45 0.89
outer loop
vertex 105 4 11
vertex 110 4 11
vertex 110 8 9
endloop
endfacet
facet normal 0.19 0.24 0.95
outer loop
vertex 105 4 11
vertex 110 8 9
vertex 105 8 10
endloop
endfacet
facet normal 0.00 -0.24 0.97
outer loop
vertex 0 8 6
vertex 5 8 6
vertex 5 12 7
endloop
endfacet
facet normal 0.00 -0.24 0.97
outer loop
vertex 0 8 6
vertex 5 12 7
vertex 0 12 7
endloop
endfacet
facet normal 0.00 -0.24 0.97
outer loop
vertex 5 8 6
vertex 10 8 6
vertex 10 12 7
endloop
endfacet
facet normal 0.00 -0.24 0.97
outer loop
vertex 5 8 6
vertex 10 12 7
vertex 5 12 7
endloop
endfacet
facet normal -0.19 -0.24 0.95
outer loop
vertex 10 8 6
vertex 15 8 7
vertex 15 12 8
endloop
endfacet
facet normal -0.19 -0.24 0.95
outer loop
vertex 10 8 6
vertex 15 12 8
vertex 10 12 7
endloop
endfacet
facet normal 0.00 -0.45 0.89
outer loop
vertex 15 8 7
vertex 20 8 7
vertex 20 12 9
endloop
endfacet
facet normal -0.19 -0.24 0.95
outer loop
vertex 15 8 7
vertex 20 12 9
vertex 15 12 8
endloop
endfacet
facet normal -0.18 -0.44 0.88
outer loop
vertex 20 8 7
vertex 25 8 8
vertex 25 12 10
endloop
endfacet
facet normal -0.18 -0.44 0.88
outer loop
vertex 20 8 7
vertex 25 12 10
vertex 20 12 9
endloop
endfacet
facet normal -0.36 -0.23 0.90
outer loop
vertex 25 8 8
vertex 30 8 10
vertex 30 12 11
endloop
endfacet
facet normal -0.18 -0.44 0.88
outer loop
vertex 25 8 8
vertex 30 12 11
vertex 25 12 10
endloop
endfacet
facet normal -0.62 -0.47 0.62
outer loop
vertex 30 8 10
vertex 35 8 15
vertex 35 12 18
endloop
endfacet
facet normal -0.81 -0.14 0.58
outer loop
vertex 30 8 10
vertex 35 12 18
vertex 30 12 11
endloop
endfacet
facet normal -0.94 0.16 0.31
outer loop
vertex 35 8 15
vertex 40 8 30
vertex 40 12 28
endloop
endfacet
facet normal -0.85 -0.32 0.42
outer loop
vertex 35 8 15
vertex 40 12 28
vertex 35 12 18
endloop
endfacet
facet normal -0.82 0.41 0.41
outer loop
vertex 40 8 30
vertex 45 8 40
vertex 45 12 36
endloop
endfacet
facet normal -0.82 0.26 0.51
outer loop
vertex 40 8 30
vertex 45 12 36
vertex 40 12 28
endloop
endfacet
facet normal 0.85 -0.24 0.47
outer loop
vertex 45 8 40
vertex 50 8 31
vertex 50 12 33
endloop
endfacet
facet normal 0.39 0.65 0.65
outer loop
vertex 45 8 40
vertex 50 12 33
vertex 45 12 36
endloop
endfacet
facet normal 0.00 0.71 0.71
outer loop
vertex 50 8 31
vertex 55 8 31
vertex 55 12 27
endloop
endfacet
facet normal 0.73 -0.30 0.61
outer loop
vertex 50 8 31
vertex 55 12 27
vertex 50 12 33
endloop
endfacet
facet normal 0.20 0.00 0.98
outer loop
vertex 55 8 31
vertex 60 8 30
vertex 60 12 30
endloop
endfacet
facet normal -0.39 0.65 0.65
outer loop
vertex 55 8 31
vertex 60 12 30
vertex 55 12 27
endloop
endfacet
facet normal -0.37 0.00 0.93
outer loop
vertex 60 8 30
vertex 65 8 32
vertex 65 12 32
endloop
endfacet
facet normal -0.37 0.00 0.93
outer loop
vertex 60 8 30
vertex 65 12 32
vertex 60 12 30
endloop
endfacet
facet normal 0.44 -0.82 0.37
outer loop
vertex 65 8 32
vertex 70 8 26
vertex 70 12 35
endloop
endfacet
facet normal -0.51 0.00 0.86
outer loop
vertex 65 8 32
vertex 70 12 35
vertex 65 12 32
endloop
endfacet
facet normal 0.22 -0.91 0.36
outer loop
vertex 70 8 26
vertex 75 8 23
vertex 75 12 33
endloop
endfacet
facet normal 0.16 -0.90 0.40
outer loop
vertex 70 8 26
vertex 75 12 33
vertex 70 12 35
endloop
endfacet
facet normal -0.39 -0.65 0.65
outer loop
vertex 75 8 23
vertex 80 8 26
vertex 80 12 30
endloop
endfacet
facet normal 0.22 -0.91 0.36
outer loop
vertex 75 8 23
vertex 80 12 30
vertex 75 12 33
endloop
endfacet
facet normal 0.36 0.23 0.90
outer loop
vertex 80 8 26
vertex 85 8 24
vertex 85 12 23
endloop
endfacet
facet normal 0.70 -0.50 0.50
outer loop
vertex 80 8 26
vertex 85 12 23
vertex 80 12 30
endloop
endfacet
facet normal 0.61 0.19 0.77
outer loop
vertex 85 8 24
vertex 90 8 20
vertex 90 12 19
endloop
endfacet
facet normal 0.61 0.19 0.77
outer loop
vertex 85 8 24
vertex 90 12 19
vertex 85 12 23
endloop
endfacet
facet normal 0.47 0.39 0.79
outer loop
vertex 90 8 20
vertex 95 8 17
vertex 95 12 15
endloop
endfacet
facet normal 0.61 0.19 0.77
outer loop
vertex 90 8 20
vertex 95 12 15
vertex 90 12 19
endloop
endfacet
facet normal 0.34 0.42 0.84
outer loop
vertex 95 8 17
vertex 100 8 15
vertex 100 12 13
endloop
endfacet
facet normal 0.34 0.42 0.84
outer loop
vertex 95 8 17
vertex 100 12 13
vertex 95 12 15
endloop
endfacet
facet normal 0.71 0.00 0.71
outer loop
vertex 100 8 15
vertex 105 8 10
vertex 105 12 10
endloop
endfacet
facet normal 0.47 0.39 0.79
outer loop
vertex 100 8 15
vertex 105 12 10
vertex 100 12 13
endloop
endfacet
facet normal 0.19 -0.24 0.95
outer loop
vertex 105 8 10
vertex 110 8 9
vertex 110 12 10
endloop
endfacet
facet normal 0.00 0.00 1.00
outer loop
vertex 105 8 10
vertex 110 12 10
vertex 105 12 10
endloop
endfacet
facet normal 0.00 -0.24 0.97
outer loop
vertex 0 12 7
vertex 5 12 7
vertex 5 16 8
endloop
endfacet
facet normal -0.20 0.00 0.98
outer loop
vertex 0 12 7
vertex 5 16 8
vertex 0 16 7
endloop
endfacet
facet normal 0.00 -0.24 0.97
outer loop
vertex 5 12 7
vertex 10 12 7
vertex 10 16 8
endloop
endfacet
facet normal 0.00 -0.24 0.97
outer loop
vertex 5 12 7
vertex 10 16 8
vertex 5 16 8
endloop
endfacet
facet normal -0.20 0.00 0.98
outer loop
vertex 10 12 7
vertex 15 12 8
vertex 15 16 8
endloop
endfacet
facet normal 0.00 -0.24 0.97
outer loop
vertex 10 12 7
vertex 15 16 8
vertex 10 16 8
endloop
endfacet
facet normal -0.20 0.00 0.98
outer loop
vertex 15 12 8
vertex 20 12 9
vertex 20 16 9
endloop
endfacet
facet normal -0.20 0.00 0.98
outer loop
vertex 15 12 8
vertex 20 16 9
vertex 15 16 8
endloop
endfacet
facet normal -0.20 0.00 0.98
outer loop
vertex 20 12 9
vertex 25 12 10
vertex 25 16 10
endloop
endfacet
facet normal -0.20 0.00 0.98
outer loop
vertex 20 12 9
vertex 25 16 10
vertex 20 16 9
endloop
endfacet
facet normal -0.19 -0.24 0.95
outer loop
vertex 25 12 10
vertex 30 12 11
vertex 30 16 12
endloop
endfacet
facet normal -0.37 0.00 0.93
outer loop
vertex 25 12 10
vertex 30 16 12
vertex 25 16 10
endloop
endfacet
facet normal -0.78 -0.28 0.56
outer loop
vertex 30 12 11
vertex 35 12 18
vertex 35 16 20
endloop
endfacet
facet normal -0.84 -0.13 0.53
outer loop
vertex 30 12 11
vertex 35 16 20
vertex 30 16 12
endloop
endfacet
facet normal -0.70 -0.62 0.35
outer loop
vertex 35 12 18
vertex 40 12 28
vertex 40 16 35
endloop
endfacet
facet normal -0.94 -0.16 0.31
outer loop
vertex 35 12 18
vertex 40 16 35
vertex 35 16 20
endloop
endfacet
facet normal -0.79 -0.37 0.49
outer loop
vertex 40 12 28
vertex 45 12 36
vertex 45 16 39
endloop
endfacet
facet normal -0.37 -0.81 0.46
outer loop
vertex 40 12 28
vertex 45 16 39
vertex 40 16 35
endloop
endfacet
facet normal 0.50 0.21 0.84
outer loop
vertex 45 12 36
vertex 50 12 33
vertex 50 16 32
endloop
endfacet
facet normal 0.75 -0.40 0.53
outer loop
vertex 45 12 36
vertex 50 16 32
vertex 45 16 39
endloop
endfacet
facet normal 0.77 0.00 0.64
outer loop
vertex 50 12 33
vertex 55 12 27
vertex 55 16 27
endloop
endfacet
facet normal 0.70 0.17 0.70
outer loop
vertex 50 12 33
vertex 55 16 27
vertex 50 16 32
endloop
endfacet
facet normal -0.35 0.73 0.58
outer loop
vertex 55 12 27
vertex 60 12 30
vertex 60 16 25
endloop
endfacet
facet normal 0.37 0.00 0.93
outer loop
vertex 55 12 27
vertex 60 16 25
vertex 55 16 27
endloop
endfacet
facet normal -0.19 0.85 0.49
outer loop
vertex 60 12 30
vertex 65 12 32
vertex 65 16 25
endloop
endfacet
facet normal 0.00 0.78 0.62
outer loop
vertex 60 12 30
vertex 65 16 25
vertex 60 16 25
endloop
endfacet
facet normal -0.35 0.73 0.58
outer loop
vertex 65 12 32
vertex 70 12 35
vertex 70 16 30
endloop
endfacet
facet normal -0.44 0.78 0.44
outer loop
vertex 65 12 32
vertex 70 16 30
vertex 65 16 25
endloop
endfacet
facet normal 0.37 0.00 0.93
outer loop
vertex 70 12 35
vertex 75 12 33
vertex 75 16 33
endloop
endfacet
facet normal -0.35 0.73 0.58
outer loop
vertex 70 12 35
vertex 75 16 33
vertex 70 16 30
endloop
endfacet
facet normal 0.50 -0.21 0.84
outer loop
vertex 75 12 33
vertex 80 12 30
vertex 80 16 31
endloop
endfacet
facet normal 0.37 0.00 0.93
outer loop
vertex 75 12 33
vertex 80 16 31
vertex 75 16 33
endloop
endfacet
facet normal 0.81 0.14 0.58
outer loop
vertex 80 12 30
vertex 85 12 23
vertex 85 16 22
endloop
endfacet
facet normal 0.87 -0.12 0.48
outer loop
vertex 80 12 30
vertex 85 16 22
vertex 80 16 31
endloop
endfacet
facet normal 0.62 0.00 0.78
outer loop
vertex 85 12 23
vertex 90 12 19
vertex 90 16 19
endloop
endfacet
facet normal 0.50 0.21 0.84
outer loop
vertex 85 12 23
vertex 90 16 19
vertex 85 16 22
endloop
endfacet
facet normal 0.54 -0.51 0.67
outer loop
vertex 90 12 19
vertex 95 12 15
vertex 95 16 18
endloop
endfacet
facet normal 0.20 0.00 0.98
outer loop
vertex 90 12 19
vertex 95 16 18
vertex 90 16 19
endloop
endfacet
facet normal 0.37 0.00 0.93
outer loop
vertex 95 12 15
vertex 100 12 13
vertex 100 16 13
endloop
endfacet
facet normal 0.62 -0.47 0.62
outer loop
vertex 95 12 15
vertex 100 16 13
vertex 95 16 18
endloop
endfacet
facet normal 0.50 0.21 0.84
outer loop
vertex 100 12 13
vertex 105 12 10
vertex 105 16 9
endloop
endfacet
facet normal 0.62 0.00 0.78
outer loop
vertex 100 12 13
vertex 105 16 9
vertex 100 16 13
endloop
endfacet
facet normal 0.00 0.45 0.89
outer loop
vertex 105 12 10
vertex 110 12 10
vertex 110 16 8
endloop
endfacet
facet normal 0.19 0.24 0.95
outer loop
vertex 105 12 10
vertex 110 16 8
vertex 105 16 9
endloop
endfacet
facet normal -0.18 0.44 0.88
outer loop
vertex 0 16 7
vertex 5 16 8
vertex 5 20 6
endloop
endfacet
facet normal 0.20 0.00 0.98
outer loop
vertex 0 16 7
vertex 5 20 6
vertex 0 20 7
endloop
endfacet
facet normal 0.00 0.24 0.97
outer loop
vertex 5 16 8
vertex 10 16 8
vertex 10 20 7
endloop
endfacet
facet normal -0.18 0.44 0.88
outer loop
vertex 5 16 8
vertex 10 20 7
vertex 5 20 6
endloop
endfacet
facet normal 0.00 0.24 0.97
outer loop
vertex 10 16 8
vertex 15 16 8
vertex 15 20 7
endloop
endfacet
facet normal 0.00 0.24 0.97
outer loop
vertex 10 16 8
vertex 15 20 7
vertex 10 20 7
endloop
endfacet
facet normal -0.19 0.24 0.95
outer loop
vertex 15 16 8
vertex 20 16 9
vertex 20 20 8
endloop
endfacet
facet normal -0.19 0.24 0.95
outer loop
vertex 15 16 8
vertex 20 20 8
vertex 15 20 7
endloop
endfacet
facet normal -0.19 0.24 0.95
outer loop
vertex 20 16 9
vertex 25 16 10
vertex 25 20 9
endloop
endfacet
facet normal -0.19 0.24 0.95
outer loop
vertex 20 16 9
vertex 25 20 9
vertex 20 20 8
endloop
endfacet
facet normal -0.34 0.42 0.84
outer loop
vertex 25 16 10
vertex 30 16 12
vertex 30 20 10
endloop
endfacet
facet normal -0.19 0.24 0.95
outer loop
vertex 25 16 10
vertex 30 20 10
vertex 25 20 9
endloop
endfacet
facet normal -0.71 0.55 0.44
outer loop
vertex 30 16 12
vertex 35 16 20
vertex 35 20 15
endloop
endfacet
facet normal -0.67 0.33 0.67
outer loop
vertex 30 16 12
vertex 35 20 15
vertex 30 20 10
endloop
endfacet
facet normal -0.94 0.16 0.31
outer loop
vertex 35 16 20
vertex 40 16 35
vertex 40 20 33
endloop
endfacet
facet normal -0.91 0.32 0.25
outer loop
vertex 35 16 20
vertex 40 20 33
vertex 35 20 15
endloop
endfacet
facet normal -0.61 -0.19 0.77
outer loop
vertex 40 16 35
vertex 45 16 39
vertex 45 20 40
endloop
endfacet
facet normal -0.78 0.28 0.56
outer loop
vertex 40 16 35
vertex 45 20 40
vertex 40 20 33
endloop
endfacet
facet normal 0.81 -0.14 0.58
outer loop
vertex 45 16 39
vertex 50 16 32
vertex 50 20 33
endloop
endfacet
facet normal 0.81 -0.14 0.58
outer loop
vertex 45 16 39
vertex 50 20 33
vertex 45 20 40
endloop
endfacet
facet normal 0.62 0.47 0.62
outer loop
vertex 50 16 32
vertex 55 16 27
vertex 55 20 24
endloop
endfacet
facet normal 0.87 -0.12 0.48
outer loop
vertex 50 16 32
vertex 55 20 24
vertex 50 20 33
endloop
endfacet
facet normal 0.34 0.42 0.84
outer loop
vertex 55 16 27
vertex 60 16 25
vertex 60 20 23
endloop
endfacet
facet normal 0.16 0.59 0.79
outer loop
vertex 55 16 27
vertex 60 20 23
vertex 55 20 24
endloop
endfacet
facet normal 0.00 0.00 1.00
outer loop
vertex 60 16 25
vertex 65 16 25
vertex 65 20 25
endloop
endfacet
facet normal -0.34 0.42 0.84
outer loop
vertex 60 16 25
vertex 65 20 25
vertex 60 20 23
endloop
endfacet
facet normal -0.58 0.58 0.58
outer loop
vertex 65 16 25
vertex 70 16 30
vertex 70 20 26
endloop
endfacet
facet normal -0.20 0.00 0.98
outer loop
vertex 65 16 25
vertex 70 20 26
vertex 65 20 25
endloop
endfacet
facet normal -0.32 0.79 0.53
outer loop
vertex 70 16 30
vertex 75 16 33
vertex 75 20 27
endloop
endfacet
facet normal -0.14 0.70 0.70
outer loop
vertex 70 16 30
vertex 75 20 27
vertex 70 20 26
endloop
endfacet
facet normal 0.15 0.92 0.37
outer loop
vertex 75 16 33
vertex 80 16 31
vertex 80 20 21
endloop
endfacet
facet normal 0.55 0.69 0.46
outer loop
vertex 75 16 33
vertex 80 20 21
vertex 75 20 27
endloop
endfacet
facet normal 0.79 0.44 0.44
outer loop
vertex 80 16 31
vertex 85 16 22
vertex 85 20 18
endloop
endfacet
facet normal 0.22 0.91 0.36
outer loop
vertex 80 16 31
vertex 85 20 18
vertex 80 20 21
endloop
endfacet
facet normal 0.39 0.65 0.65
outer loop
vertex 85 16 22
vertex 90 16 19
vertex 90 20 15
endloop
endfacet
facet normal 0.39 0.65 0.65
outer loop
vertex 85 16 22
vertex 90 20 15
vertex 85 20 18
endloop
endfacet
facet normal 0.16 0.59 0.79
outer loop
vertex 90 16 19
vertex 95 16 18
vertex 95 20 15
endloop
endfacet
facet normal 0.00 0.71 0.71
outer loop
vertex 90 16 19
vertex 95 20 15
vertex 90 20 15
endloop
endfacet
facet normal 0.70 0.17 0.70
outer loop
vertex 95 16 18
vertex 100 16 13
vertex 100 20 12
endloop
endfacet
facet normal 0.43 0.54 0.72
outer loop
vertex 95 16 18
vertex 100 20 12
vertex 95 20 15
endloop
endfacet
facet normal 0.61 0.19 0.77
outer loop
vertex 100 16 13
vertex 105 16 9
vertex 105 20 8
endloop
endfacet
facet normal 0.61 0.19 0.77
outer loop
vertex 100 16 13
vertex 105 20 8
vertex 100 20 12
endloop
endfacet
facet normal 0.20 0.00 0.98
outer loop
vertex 105 16 9
vertex 110 16 8
vertex 110 20 8
endloop
endfacet
facet normal 0.00 0.24 0.97
outer loop
vertex 105 16 9
vertex 110 20 8
vertex 105 20 8
endloop
endfacet
facet normal 0.16 -0.59 0.79
outer loop
vertex 0 20 7
vertex 5 20 6
vertex 5 24 9
endloop
endfacet
facet normal -0.37 0.00 0.93
outer loop
vertex 0 20 7
vertex 5 24 9
vertex 0 24 7
endloop
endfacet
facet normal -0.19 -0.24 0.95
outer loop
vertex 5 20 6
vertex 10 20 7
vertex 10 24 8
endloop
endfacet
facet normal 0.16 -0.59 0.79
outer loop
vertex 5 20 6
vertex 10 24 8
vertex 5 24 9
endloop
endfacet
facet normal 0.00 -0.24 0.97
outer loop
vertex 10 20 7
vertex 15 20 7
vertex 15 24 8
endloop
endfacet
facet normal 0.00 -0.24 0.97
outer loop
vertex 10 20 7
vertex 15 24 8
vertex 10 24 8
endloop
endfacet
facet normal -0.20 0.00 0.98
outer loop
vertex 15 20 7
vertex 20 20 8
vertex 20 24 8
endloop
endfacet
facet normal 0.00 -0.24 0.97
outer loop
vertex 15 20 7
vertex 20 24 8
vertex 15 24 8
endloop
endfacet
facet normal -0.18 -0.44 0.88
outer loop
vertex 20 20 8
vertex 25 20 9
vertex 25 24 11
endloop
endfacet
facet normal -0.51 0.00 0.86
outer loop
vertex 20 20 8
vertex 25 24 11
vertex 20 24 8
endloop
endfacet
facet normal -0.19 -0.24 0.95
outer loop
vertex 25 20 9
vertex 30 20 10
vertex 30 24 11
endloop
endfacet
facet normal 0.00 -0.45 0.89
outer loop
vertex 25 20 9
vertex 30 24 11
vertex 25 24 11
endloop
endfacet
facet normal -0.67 -0.33 0.67
outer loop
vertex 30 20 10
vertex 35 20 15
vertex 35 24 17
endloop
endfacet
facet normal -0.76 -0.16 0.63
outer loop
vertex 30 20 10
vertex 35 24 17
vertex 30 24 11
endloop
endfacet
facet normal -0.94 0.20 0.26
outer loop
vertex 35 20 15
vertex 40 20 33
vertex 40 24 30
endloop
endfacet
facet normal -0.92 -0.18 0.35
outer loop
vertex 35 20 15
vertex 40 24 30
vertex 35 24 17
endloop
endfacet
facet normal -0.81 0.00 0.58
outer loop
vertex 40 20 33
vertex 45 20 40
vertex 45 24 40
endloop
endfacet
facet normal -0.85 0.32 0.42
outer loop
vertex 40 20 33
vertex 45 24 40
vertex 40 24 30
endloop
endfacet
facet normal 0.78 0.28 0.56
outer loop
vertex 45 20 40
vertex 50 20 33
vertex 50 24 31
endloop
endfacet
facet normal 0.87 0.00 0.49
outer loop
vertex 45 20 40
vertex 50 24 31
vertex 45 24 40
endloop
endfacet
facet normal 0.87 -0.12 0.48
outer loop
vertex 50 20 33
vertex 55 20 24
vertex 55 24 25
endloop
endfacet
facet normal 0.73 0.30 0.61
outer loop
vertex 50 20 33
vertex 55 24 25
vertex 50 24 31
endloop
endfacet
facet normal 0.18 0.44 0.88
outer loop
vertex 55 20 24
vertex 60 20 23
vertex 60 24 21
endloop
endfacet
facet normal 0.61 -0.19 0.77
outer loop
vertex 55 20 24
vertex 60 24 21
vertex 55 24 25
endloop
endfacet
facet normal -0.27 0.68 0.68
outer loop
vertex 60 20 23
vertex 65 20 25
vertex 65 24 21
endloop
endfacet
facet normal 0.00 0.45 0.89
outer loop
vertex 60 20 23
vertex 65 24 21
vertex 60 24 21
endloop
endfacet
facet normal -0.16 0.59 0.79
outer loop
vertex 65 20 25
vertex 70 20 26
vertex 70 24 23
endloop
endfacet
facet normal -0.27 0.68 0.68
outer loop
vertex 65 20 25
vertex 70 24 23
vertex 65 24 21
endloop
endfacet
facet normal -0.12 0.77 0.62
outer loop
vertex 70 20 26
vertex 75 20 27
vertex 75 24 22
endloop
endfacet
facet normal 0.16 0.59 0.79
outer loop
vertex 70 20 26
vertex 75 24 22
vertex 70 24 23
endloop
endfacet
facet normal 0.77 0.00 0.64
outer loop
vertex 75 20 27
vertex 80 20 21
vertex 80 24 21
endloop
endfacet
facet normal 0.12 0.77 0.62
outer loop
vertex 75 20 27
vertex 80 24 21
vertex 75 24 22
endloop
endfacet
facet normal 0.51 0.00 0.86
outer loop
vertex 80 20 21
vertex 85 20 18
vertex 85 24 18
endloop
endfacet
facet normal 0.51 0.00 0.86
outer loop
vertex 80 20 21
vertex 85 24 18
vertex 80 24 21
endloop
endfacet
facet normal 0.51 0.00 0.86
outer loop
vertex 85 20 18
vertex 90 20 15
vertex 90 24 15
endloop
endfacet
facet normal 0.51 0.00 0.86
outer loop
vertex 85 20 18
vertex 90 24 15
vertex 85 24 18
endloop
endfacet
facet normal 0.00 0.00 1.00
outer loop
vertex 90 20 15
vertex 95 20 15
vertex 95 24 15
endloop
endfacet
facet normal 0.00 0.00 1.00
outer loop
vertex 90 20 15
vertex 95 24 15
vertex 90 24 15
endloop
endfacet
facet normal 0.50 0.21 0.84
outer loop
vertex 95 20 15
vertex 100 20 12
vertex 100 24 11
endloop
endfacet
facet normal 0.62 0.00 0.78
outer loop
vertex 95 20 15
vertex 100 24 11
vertex 95 24 15
endloop
endfacet
facet normal 0.45 -0.70 0.56
outer loop
vertex 100 20 12
vertex 105 20 8
vertex 105 24 13
endloop
endfacet
facet normal -0.36 0.23 0.90
outer loop
vertex 100 20 12
vertex 105 24 13
vertex 100 24 11
endloop
endfacet
facet normal 0.00 -0.45 0.89
outer loop
vertex 105 20 8
vertex 110 20 8
vertex 110 24 10
endloop
endfacet
facet normal 0.35 -0.73 0.58
outer loop
vertex 105 20 8
vertex 110 24 10
vertex 105 24 13
endloop
endfacet
facet normal -0.34 0.42 0.84
outer loop
vertex 0 24 7
vertex 5 24 9
vertex 5 28 7
endloop
endfacet
facet normal 0.00 0.00 1.00
outer loop
vertex 0 24 7
vertex 5 28 7
vertex 0 28 7
endloop
endfacet
facet normal 0.19 0.24 0.95
outer loop
vertex 5 24 9
vertex 10 24 8
vertex 10 28 7
endloop
endfacet
facet normal 0.00 0.45 0.89
outer loop
vertex 5 24 9
vertex 10 28 7
vertex 5 28 7
endloop
endfacet
facet normal 0.00 0.24 0.97
outer loop
vertex 10 24 8
vertex 15 24 8
vertex 15 28 7
endloop
endfacet
facet normal 0.00 0.24 0.97
outer loop
vertex 10 24 8
vertex 15 28 7
vertex 10 28 7
endloop
endfacet
facet normal 0.00 0.00 1.00
outer loop
vertex 15 24 8
vertex 20 24 8
vertex 20 28 8
endloop
endfacet
facet normal -0.19 0.24 0.95
outer loop
vertex 15 24 8
vertex 20 28 8
vertex 15 28 7
endloop
endfacet
facet normal -0.47 0.39 0.79
outer loop
vertex 20 24 8
vertex 25 24 11
vertex 25 28 9
endloop
endfacet
facet normal -0.20 0.00 0.98
outer loop
vertex 20 24 8
vertex 25 28 9
vertex 20 28 8
endloop
endfacet
facet normal 0.00 0.00 1.00
outer loop
vertex 25 24 11
vertex 30 24 11
vertex 30 28 11
endloop
endfacet
facet normal -0.34 0.42 0.84
outer loop
vertex 25 24 11
vertex 30 28 11
vertex 25 28 9
endloop
endfacet
facet normal -0.77 0.00 0.64
outer loop
vertex 30 24 11
vertex 35 24 17
vertex 35 28 17
endloop
endfacet
facet normal -0.77 0.00 0.64
outer loop
vertex 30 24 11
vertex 35 28 17
vertex 30 28 11
endloop
endfacet
facet normal -0.85 -0.41 0.33
outer loop
vertex 35 24 17
vertex 40 24 30
vertex 40 28 35
endloop
endfacet
facet normal -0.96 0.00 0.27
outer loop
vertex 35 24 17
vertex 40 28 35
vertex 35 28 17
endloop
endfacet
facet normal -0.89 0.00 0.45
outer loop
vertex 40 24 30
vertex 45 24 40
vertex 45 28 40
endloop
endfacet
facet normal -0.53 -0.66 0.53
outer loop
vertex 40 24 30
vertex 45 28 40
vertex 40 28 35
endloop
endfacet
facet normal 0.79 0.44 0.44
outer loop
vertex 45 24 40
vertex 50 24 31
vertex 50 28 27
endloop
endfacet
facet normal 0.93 0.00 0.36
outer loop
vertex 45 24 40
vertex 50 28 27
vertex 45 28 40
endloop
endfacet
facet normal 0.76 0.16 0.63
outer loop
vertex 50 24 31
vertex 55 24 25
vertex 55 28 24
endloop
endfacet
facet normal 0.39 0.65 0.65
outer loop
vertex 50 24 31
vertex 55 28 24
vertex 50 28 27
endloop
endfacet
facet normal 0.61 -0.19 0.77
outer loop
vertex 55 24 25
vertex 60 24 21
vertex 60 28 22
endloop
endfacet
facet normal 0.36 0.23 0.90
outer loop
vertex 55 24 25
vertex 60 28 22
vertex 55 28 24
endloop
endfacet
facet normal 0.00 -0.24 0.97
outer loop
vertex 60 24 21
vertex 65 24 21
vertex 65 28 22
endloop
endfacet
facet normal 0.00 -0.24 0.97
outer loop
vertex 60 24 21
vertex 65 28 22
vertex 60 28 22
endloop
endfacet
facet normal -0.36 0.23 0.90
outer loop
vertex 65 24 21
vertex 70 24 23
vertex 70 28 22
endloop
endfacet
facet normal 0.00 -0.24 0.97
outer loop
vertex 65 24 21
vertex 70 28 22
vertex 65 28 22
endloop
endfacet
facet normal 0.20 0.00 0.98
outer loop
vertex 70 24 23
vertex 75 24 22
vertex 75 28 22
endloop
endfacet
facet normal 0.00 0.24 0.97
outer loop
vertex 70 24 23
vertex 75 28 22
vertex 70 28 22
endloop
endfacet
facet normal 0.20 0.00 0.98
outer loop
vertex 75 24 22
vertex 80 24 21
vertex 80 28 21
endloop
endfacet
facet normal 0.20 0.00 0.98
outer loop
vertex 75 24 22
vertex 80 28 21
vertex 75 28 22
endloop
endfacet
facet normal 0.50 0.21 0.84
outer loop
vertex 80 24 21
vertex 85 24 18
vertex 85 28 17
endloop
endfacet
facet normal 0.62 0.00 0.78
outer loop
vertex 80 24 21
vertex 85 28 17
vertex 80 28 21
endloop
endfacet
facet normal 0.47 -0.39 0.79
outer loop
vertex 85 24 18
vertex 90 24 15
vertex 90 28 17
endloop
endfacet
facet normal 0.00 0.24 0.97
outer loop
vertex 85 24 18
vertex 90 28 17
vertex 85 28 17
endloop
endfacet
facet normal 0.00 -0.24 0.97
outer loop
vertex 90 24 15
vertex 95 24 15
vertex 95 28 16
endloop
endfacet
facet normal 0.18 -0.44 0.88
outer loop
vertex 90 24 15
vertex 95 28 16
vertex 90 28 17
endloop
endfacet
facet normal 0.61 -0.19 0.77
outer loop
vertex 95 24 15
vertex 100 24 11
vertex 100 28 12
endloop
endfacet
facet normal 0.61 -0.19 0.77
outer loop
vertex 95 24 15
vertex 100 28 12
vertex 95 28 16
endloop
endfacet
facet normal -0.27 0.68 0.68
outer loop
vertex 100 24 11
vertex 105 24 13
vertex 105 28 9
endloop
endfacet
facet normal 0.50 -0.21 0.84
outer loop
vertex 100 24 11
vertex 105 28 9
vertex 100 28 12
endloop
endfacet
facet normal 0.47 0.39 0.79
outer loop
vertex 105 24 13
vertex 110 24 10
vertex 110 28 8
endloop
endfacet
facet normal 0.14 0.70 0.70
outer loop
vertex 105 24 13
vertex 110 28 8
vertex 105 28 9
endloop
endfacet
facet normal 0.00 0.00 1.00
outer loop
vertex 0 28 7
vertex 5 28 7
vertex 5 32 7
endloop
endfacet
facet normal 0.00 0.00 1.00
outer loop
vertex 0 28 7
vertex 5 32 7
vertex 0 32 7
endloop
endfacet
facet normal 0.00 -0.45 0.89
outer loop
vertex 5 28 7
vertex 10 28 7
vertex 10 32 9
endloop
endfacet
facet normal -0.37 0.00 0.93
outer loop
vertex 5 28 7
vertex 10 32 9
vertex 5 32 7
endloop
endfacet
facet normal 0.00 -0.24 0.97
outer loop
vertex 10 28 7
vertex 15 28 7
vertex 15 32 8
endloop
endfacet
facet normal 0.18 -0.44 0.88
outer loop
vertex 10 28 7
vertex 15 32 8
vertex 10 32 9
endloop
endfacet
facet normal -0.14 -0.70 0.70
outer loop
vertex 15 28 7
vertex 20 28 8
vertex 20 32 12
endloop
endfacet
facet normal -0.61 -0.19 0.77
outer loop
vertex 15 28 7
vertex 20 32 12
vertex 15 32 8
endloop
endfacet
facet normal -0.18 -0.44 0.88
outer loop
vertex 20 28 8
vertex 25 28 9
vertex 25 32 11
endloop
endfacet
facet normal 0.14 -0.70 0.70
outer loop
vertex 20 28 8
vertex 25 32 11
vertex 20 32 12
endloop
endfacet
facet normal -0.27 -0.68 0.68
outer loop
vertex 25 28 9
vertex 30 28 11
vertex 30 32 15
endloop
endfacet
facet normal -0.58 -0.36 0.73
outer loop
vertex 25 28 9
vertex 30 32 15
vertex 25 32 11
endloop
endfacet
facet normal -0.51 -0.75 0.43
outer loop
vertex 30 28 11
vertex 35 28 17
vertex 35 32 24
endloop
endfacet
facet normal -0.79 -0.44 0.44
outer loop
vertex 30 28 11
vertex 35 32 24
vertex 30 32 15
endloop
endfacet
facet normal -0.91 -0.32 0.25
outer loop
vertex 35 28 17
vertex 40 28 35
vertex 40 32 40
endloop
endfacet
facet normal -0.85 -0.46 0.26
outer loop
vertex 35 28 17
vertex 40 32 40
vertex 35 32 24
endloop
endfacet
facet normal -0.70 0.17 0.70
outer loop
vertex 40 28 35
vertex 45 28 40
vertex 45 32 39
endloop
endfacet
facet normal 0.12 -0.77 0.62
outer loop
vertex 40 28 35
vertex 45 32 39
vertex 40 32 40
endloop
endfacet
facet normal 0.93 0.09 0.36
outer loop
vertex 45 28 40
vertex 50 28 27
vertex 50 32 26
endloop
endfacet
facet normal 0.93 0.09 0.36
outer loop
vertex 45 28 40
vertex 50 32 26
vertex 45 32 39
endloop
endfacet
facet normal 0.43 0.54 0.72
outer loop
vertex 50 28 27
vertex 55 28 24
vertex 55 32 21
endloop
endfacet
facet normal 0.70 0.17 0.70
outer loop
vertex 50 28 27
vertex 55 32 21
vertex 50 32 26
endloop
endfacet
facet normal 0.34 -0.42 0.84
outer loop
vertex 55 28 24
vertex 60 28 22
vertex 60 32 24
endloop
endfacet
facet normal -0.43 0.54 0.72
outer loop
vertex 55 28 24
vertex 60 32 24
vertex 55 32 21
endloop
endfacet
facet normal 0.00 -0.78 0.62
outer loop
vertex 60 28 22
vertex 65 28 22
vertex 65 32 27
endloop
endfacet
facet normal -0.47 -0.39 0.79
outer loop
vertex 60 28 22
vertex 65 32 27
vertex 60 32 24
endloop
endfacet
facet normal 0.00 -0.89 0.45
outer loop
vertex 65 28 22
vertex 70 28 22
vertex 70 32 30
endloop
endfacet
facet normal -0.35 -0.73 0.58
outer loop
vertex 65 28 22
vertex 70 32 30
vertex 65 32 27
endloop
endfacet
facet normal 0.00 -0.97 0.26
outer loop
vertex 70 28 22
vertex 75 28 22
vertex 75 32 37
endloop
endfacet
facet normal -0.53 -0.76 0.38
outer loop
vertex 70 28 22
vertex 75 32 37
vertex 70 32 30
endloop
endfacet
facet normal 0.11 -0.83 0.55
outer loop
vertex 75 28 22
vertex 80 28 21
vertex 80 32 27
endloop
endfacet
facet normal 0.46 -0.86 0.23
outer loop
vertex 75 28 22
vertex 80 32 27
vertex 75 32 37
endloop
endfacet
facet normal 0.58 -0.36 0.73
outer loop
vertex 80 28 21
vertex 85 28 17
vertex 85 32 19
endloop
endfacet
facet normal 0.66 -0.62 0.41
outer loop
vertex 80 28 21
vertex 85 32 19
vertex 80 32 27
endloop
endfacet
facet normal 0.00 0.00 1.00
outer loop
vertex 85 28 17
vertex 90 28 17
vertex 90 32 17
endloop
endfacet
facet normal 0.34 -0.42 0.84
outer loop
vertex 85 28 17
vertex 90 32 17
vertex 85 32 19
endloop
endfacet
facet normal 0.18 0.44 0.88
outer loop
vertex 90 28 17
vertex 95 28 16
vertex 95 32 14
endloop
endfacet
facet normal 0.51 0.00 0.86
outer loop
vertex 90 28 17
vertex 95 32 14
vertex 90 32 17
endloop
endfacet
facet normal 0.61 0.19 0.77
outer loop
vertex 95 28 16
vertex 100 28 12
vertex 100 32 11
endloop
endfacet
facet normal 0.47 0.39 0.79
outer loop
vertex 95 28 16
vertex 100 32 11
vertex 95 32 14
endloop
endfacet
facet normal 0.51 0.00 0.86
outer loop
vertex 100 28 12
vertex 105 28 9
vertex 105 32 9
endloop
endfacet
facet normal 0.36 0.23 0.90
outer loop
vertex 100 28 12
vertex 105 32 9
vertex 100 32 11
endloop
endfacet
facet normal 0.20 0.00 0.98
outer loop
vertex 105 28 9
vertex 110 28 8
vertex 110 32 8
endloop
endfacet
facet normal 0.20 0.00 0.98
outer loop
vertex 105 28 9
vertex 110 32 8
vertex 105 32 9
endloop
endfacet
facet normal 0.00 0.00 1.00
outer loop
vertex 0 32 7
vertex 5 32 7
vertex 5 36 7
endloop
endfacet
facet normal 0.00 0.00 1.00
outer loop
vertex 0 32 7
vertex 5 36 7
vertex 0 36 7
endloop
endfacet
facet normal -0.36 0.23 0.90
outer loop
vertex 5 32 7
vertex 10 32 9
vertex 10 36 8
endloop
endfacet
facet normal -0.20 0.00 0.98
outer loop
vertex 5 32 7
vertex 10 36 8
vertex 5 36 7
endloop
endfacet
facet normal 0.20 0.00 0.98
outer loop
vertex 10 32 9
vertex 15 32 8
vertex 15 36 8
endloop
endfacet
facet normal 0.00 0.24 0.97
outer loop
vertex 10 32 9
vertex 15 36 8
vertex 10 36 8
endloop
endfacet
facet normal -0.49 0.62 0.62
outer loop
vertex 15 32 8
vertex 20 32 12
vertex 20 36 8
endloop
endfacet
facet normal 0.00 0.00 1.00
outer loop
vertex 15 32 8
vertex 20 36 8
vertex 15 36 8
endloop
endfacet
facet normal 0.19 0.24 0.95
outer loop
vertex 20 32 12
vertex 25 32 11
vertex 25 36 10
endloop
endfacet
facet normal -0.27 0.68 0.68
outer loop
vertex 20 32 12
vertex 25 36 10
vertex 20 36 8
endloop
endfacet
facet normal -0.54 0.51 0.67
outer loop
vertex 25 32 11
vertex 30 32 15
vertex 30 36 12
endloop
endfacet
facet normal -0.36 0.23 0.90
outer loop
vertex 25 32 11
vertex 30 36 12
vertex 25 36 10
endloop
endfacet
facet normal -0.82 0.34 0.46
outer loop
vertex 30 32 15
vertex 35 32 24
vertex 35 36 21
endloop
endfacet
facet normal -0.82 0.34 0.46
outer loop
vertex 30 32 15
vertex 35 36 21
vertex 30 36 12
endloop
endfacet
facet normal -0.91 0.29 0.29
outer loop
vertex 35 32 24
vertex 40 32 40
vertex 40 36 36
endloop
endfacet
facet normal -0.92 0.23 0.31
outer loop
vertex 35 32 24
vertex 40 36 36
vertex 35 36 21
endloop
endfacet
facet normal 0.20 0.00 0.98
outer loop
vertex 40 32 40
vertex 45 32 39
vertex 45 36 39
endloop
endfacet
facet normal -0.39 0.65 0.65
outer loop
vertex 40 32 40
vertex 45 36 39
vertex 40 36 36
endloop
endfacet
facet normal 0.88 -0.34 0.34
outer loop
vertex 45 32 39
vertex 50 32 26
vertex 50 36 30
endloop
endfacet
facet normal 0.87 0.00 0.49
outer loop
vertex 45 32 39
vertex 50 36 30
vertex 45 36 39
endloop
endfacet
facet normal 0.71 0.00 0.71
outer loop
vertex 50 32 26
vertex 55 32 21
vertex 55 36 21
endloop
endfacet
facet normal 0.79 -0.44 0.44
outer loop
vertex 50 32 26
vertex 55 36 21
vertex 50 36 30
endloop
endfacet
facet normal -0.32 0.79 0.53
outer loop
vertex 55 32 21
vertex 60 32 24
vertex 60 36 18
endloop
endfacet
facet normal 0.51 0.00 0.86
outer loop
vertex 55 32 21
vertex 60 36 18
vertex 55 36 21
endloop
endfacet
facet normal -0.26 0.86 0.43
outer loop
vertex 60 32 24
vertex 65 32 27
vertex 65 36 19
endloop
endfacet
facet normal -0.11 0.83 0.55
outer loop
vertex 60 32 24
vertex 65 36 19
vertex 60 36 18
endloop
endfacet
facet normal -0.20 0.92 0.33
outer loop
vertex 65 32 27
vertex 70 32 30
vertex 70 36 19
endloop
endfacet
facet normal 0.00 0.89 0.45
outer loop
vertex 65 32 27
vertex 70 36 19
vertex 65 36 19
endloop
endfacet
facet normal -0.29 0.93 0.21
outer loop
vertex 70 32 30
vertex 75 32 37
vertex 75 36 19
endloop
endfacet
facet normal 0.00 0.94 0.34
outer loop
vertex 70 32 30
vertex 75 36 19
vertex 70 36 19
endloop
endfacet
facet normal 0.63 0.71 0.32
outer loop
vertex 75 32 37
vertex 80 32 27
vertex 80 36 18
endloop
endfacet
facet normal 0.04 0.98 0.22
outer loop
vertex 75 32 37
vertex 80 36 18
vertex 75 36 19
endloop
endfacet
facet normal 0.79 0.37 0.49
outer loop
vertex 80 32 27
vertex 85 32 19
vertex 85 36 16
endloop
endfacet
facet normal 0.16 0.90 0.40
outer loop
vertex 80 32 27
vertex 85 36 16
vertex 80 36 18
endloop
endfacet
facet normal 0.34 0.42 0.84
outer loop
vertex 85 32 19
vertex 90 32 17
vertex 90 36 15
endloop
endfacet
facet normal 0.16 0.59 0.79
outer loop
vertex 85 32 19
vertex 90 36 15
vertex 85 36 16
endloop
endfacet
facet normal 0.51 0.00 0.86
outer loop
vertex 90 32 17
vertex 95 32 14
vertex 95 36 14
endloop
endfacet
facet normal 0.18 0.44 0.88
outer loop
vertex 90 32 17
vertex 95 36 14
vertex 90 36 15
endloop
endfacet
facet normal 0.50 -0.21 0.84
outer loop
vertex 95 32 14
vertex 100 32 11
vertex 100 36 12
endloop
endfacet
facet normal 0.37 0.00 0.93
outer loop
vertex 95 32 14
vertex 100 36 12
vertex 95 36 14
endloop
endfacet
facet normal 0.36 -0.23 0.90
outer loop
vertex 100 32 11
vertex 105 32 9
vertex 105 36 10
endloop
endfacet
facet normal 0.36 -0.23 0.90
outer loop
vertex 100 32 11
vertex 105 36 10
vertex 100 36 12
endloop
endfacet
facet normal 0.19 -0.24 0.95
outer loop
vertex 105 32 9
vertex 110 32 8
vertex 110 36 9
endloop
endfacet
facet normal 0.19 -0.24 0.95
outer loop
vertex 105 32 9
vertex 110 36 9
vertex 105 36 10
endloop
endfacet
facet normal 0.00 -0.45 0.89
outer loop
vertex 0 36 7
vertex 5 36 7
vertex 5 40 9
endloop
endfacet
facet normal -0.19 -0.24 0.95
outer loop
vertex 0 36 7
vertex 5 40 9
vertex 0 40 8
endloop
endfacet
facet normal -0.19 -0.24 0.95
outer loop
vertex 5 36 7
vertex 10 36 8
vertex 10 40 9
endloop
endfacet
facet normal 0.00 -0.45 0.89
outer loop
vertex 5 36 7
vertex 10 40 9
vertex 5 40 9
endloop
endfacet
facet normal 0.00 -0.60 0.80
outer loop
vertex 10 36 8
vertex 15 36 8
vertex 15 40 11
endloop
endfacet
facet normal -0.36 -0.23 0.90
outer loop
vertex 10 36 8
vertex 15 40 11
vertex 10 40 9
endloop
endfacet
facet normal 0.00 -0.78 0.62
outer loop
vertex 15 36 8
vertex 20 36 8
vertex 20 40 13
endloop
endfacet
facet normal -0.30 -0.57 0.76
outer loop
vertex 15 36 8
vertex 20 40 13
vertex 15 40 11
endloop
endfacet
facet normal -0.27 -0.68 0.68
outer loop
vertex 20 36 8
vertex 25 36 10
vertex 25 40 14
endloop
endfacet
facet normal -0.12 -0.77 0.62
outer loop
vertex 20 36 8
vertex 25 40 14
vertex 20 40 13
endloop
endfacet
facet normal -0.27 -0.68 0.68
outer loop
vertex 25 36 10
vertex 30 36 12
vertex 30 40 16
endloop
endfacet
facet normal -0.27 -0.68 0.68
outer loop
vertex 25 36 10
vertex 30 40 16
vertex 25 40 14
endloop
endfacet
facet normal -0.87 -0.12 0.48
outer loop
vertex 30 36 12
vertex 35 36 21
vertex 35 40 22
endloop
endfacet
facet normal -0.65 -0.54 0.54
outer loop
vertex 30 36 12
vertex 35 40 22
vertex 30 40 16
endloop
endfacet
facet normal -0.90 0.30 0.30
outer loop
vertex 35 36 21
vertex 40 36 36
vertex 40 40 32
endloop
endfacet
facet normal -0.89 -0.11 0.44
outer loop
vertex 35 36 21
vertex 40 40 32
vertex 35 40 22
endloop
endfacet
facet normal -0.50 -0.21 0.84
outer loop
vertex 40 36 36
vertex 45 36 39
vertex 45 40 40
endloop
endfacet
facet normal -0.75 0.47 0.47
outer loop
vertex 40 36 36
vertex 45 40 40
vertex 40 40 32
endloop
endfacet
facet normal 0.79 -0.44 0.44
outer loop
vertex 45 36 39
vertex 50 36 30
vertex 50 40 34
endloop
endfacet
facet normal 0.76 -0.16 0.63
outer loop
vertex 45 36 39
vertex 50 40 34
vertex 45 40 40
endloop
endfacet
facet normal 0.71 -0.59 0.39
outer loop
vertex 50 36 30
vertex 55 36 21
vertex 55 40 27
endloop
endfacet
facet normal 0.70 -0.50 0.50
outer loop
vertex 50 36 30
vertex 55 40 27
vertex 50 40 34
endloop
endfacet
facet normal 0.39 -0.65 0.65
outer loop
vertex 55 36 21
vertex 60 36 18
vertex 60 40 22
endloop
endfacet
facet normal 0.49 -0.73 0.49
outer loop
vertex 55 36 21
vertex 60 40 22
vertex 55 40 27
endloop
endfacet
facet normal -0.16 -0.59 0.79
outer loop
vertex 60 36 18
vertex 65 36 19
vertex 65 40 22
endloop
endfacet
facet normal 0.00 -0.71 0.71
outer loop
vertex 60 36 18
vertex 65 40 22
vertex 60 40 22
endloop
endfacet
facet normal 0.00 -0.71 0.71
outer loop
vertex 65 36 19
vertex 70 36 19
vertex 70 40 23
endloop
endfacet
facet normal -0.16 -0.59 0.79
outer loop
vertex 65 36 19
vertex 70 40 23
vertex 65 40 22
endloop
endfacet
facet normal 0.00 -0.87 0.50
outer loop
vertex 70 36 19
vertex 75 36 19
vertex 75 40 26
endloop
endfacet
facet normal -0.39 -0.65 0.65
outer loop
vertex 70 36 19
vertex 75 40 26
vertex 70 40 23
endloop
endfacet
facet normal 0.12 -0.77 0.62
outer loop
vertex 75 36 19
vertex 80 36 18
vertex 80 40 23
endloop
endfacet
facet normal 0.29 -0.83 0.48
outer loop
vertex 75 36 19
vertex 80 40 23
vertex 75 40 26
endloop
endfacet
facet normal 0.30 -0.57 0.76
outer loop
vertex 80 36 18
vertex 85 36 16
vertex 85 40 19
endloop
endfacet
facet normal 0.45 -0.70 0.56
outer loop
vertex 80 36 18
vertex 85 40 19
vertex 80 40 23
endloop
endfacet
facet normal 0.18 -0.44 0.88
outer loop
vertex 85 36 16
vertex 90 36 15
vertex 90 40 17
endloop
endfacet
facet normal 0.30 -0.57 0.76
outer loop
vertex 85 36 16
vertex 90 40 17
vertex 85 40 19
endloop
endfacet
facet normal 0.19 -0.24 0.95
outer loop
vertex 90 36 15
vertex 95 36 14
vertex 95 40 15
endloop
endfacet
facet normal 0.34 -0.42 0.84
outer loop
vertex 90 36 15
vertex 95 40 15
vertex 90 40 17
endloop
endfacet
facet normal 0.36 -0.23 0.90
outer loop
vertex 95 36 14
vertex 100 36 12
vertex 100 40 13
endloop
endfacet
facet normal 0.36 -0.23 0.90
outer loop
vertex 95 36 14
vertex 100 40 13
vertex 95 40 15
endloop
endfacet
facet normal 0.37 0.00 0.93
outer loop
vertex 100 36 12
vertex 105 36 10
vertex 105 40 10
endloop
endfacet
facet normal 0.50 -0.21 0.84
outer loop
vertex 100 36 12
vertex 105 40 10
vertex 100 40 13
endloop
endfacet
facet normal 0.19 -0.24 0.95
outer loop
vertex 105 36 10
vertex 110 36 9
vertex 110 40 10
endloop
endfacet
facet normal 0.00 0.00 1.00
outer loop
vertex 105 36 10
vertex 110 40 10
vertex 105 40 10
endloop
endfacet
facet normal -0.18 0.44 0.88
outer loop
vertex 0 40 8
vertex 5 40 9
vertex 5 44 7
endloop
endfacet
facet normal 0.00 0.24 0.97
outer loop
vertex 0 40 8
vertex 5 44 7
vertex 0 44 7
endloop
endfacet
facet normal 0.00 0.45 0.89
outer loop
vertex 5 40 9
vertex 10 40 9
vertex 10 44 7
endloop
endfacet
facet normal 0.00 0.45 0.89
outer loop
vertex 5 40 9
vertex 10 44 7
vertex 5 44 7
endloop
endfacet
facet normal -0.27 0.68 0.68
outer loop
vertex 10 40 9
vertex 15 40 11
vertex 15 44 7
endloop
endfacet
facet normal 0.00 0.45 0.89
outer loop
vertex 10 40 9
vertex 15 44 7
vertex 10 44 7
endloop
endfacet
facet normal -0.24 0.76 0.61
outer loop
vertex 15 40 11
vertex 20 40 13
vertex 20 44 8
endloop
endfacet
facet normal -0.14 0.70 0.70
outer loop
vertex 15 40 11
vertex 20 44 8
vertex 15 44 7
endloop
endfacet
facet normal -0.12 0.77 0.62
outer loop
vertex 20 40 13
vertex 25 40 14
vertex 25 44 9
endloop
endfacet
facet normal -0.12 0.77 0.62
outer loop
vertex 20 40 13
vertex 25 44 9
vertex 20 44 8
endloop
endfacet
facet normal -0.27 0.68 0.68
outer loop
vertex 25 40 14
vertex 30 40 16
vertex 30 44 12
endloop
endfacet
facet normal -0.35 0.73 0.58
outer loop
vertex 25 40 14
vertex 30 44 12
vertex 25 44 9
endloop
endfacet
facet normal -0.65 0.54 0.54
outer loop
vertex 30 40 16
vertex 35 40 22
vertex 35 44 18
endloop
endfacet
facet normal -0.65 0.54 0.54
outer loop
vertex 30 40 16
vertex 35 44 18
vertex 30 44 12
endloop
endfacet
facet normal -0.85 -0.32 0.42
outer loop
vertex 35 40 22
vertex 40 40 32
vertex 40 44 35
endloop
endfacet
facet normal -0.92 0.27 0.27
outer loop
vertex 35 40 22
vertex 40 44 35
vertex 35 44 18
endloop
endfacet
facet normal -0.85 0.00 0.53
outer loop
vertex 40 40 32
vertex 45 40 40
vertex 45 44 40
endloop
endfacet
facet normal -0.62 -0.47 0.62
outer loop
vertex 40 40 32
vertex 45 44 40
vertex 40 44 35
endloop
endfacet
facet normal 0.55 0.69 0.46
outer loop
vertex 45 40 40
vertex 50 40 34
vertex 50 44 28
endloop
endfacet
facet normal 0.92 0.00 0.38
outer loop
vertex 45 40 40
vertex 50 44 28
vertex 45 44 40
endloop
endfacet
facet normal 0.53 0.76 0.38
outer loop
vertex 50 40 34
vertex 55 40 27
vertex 55 44 19
endloop
endfacet
facet normal 0.71 0.59 0.39
outer loop
vertex 50 40 34
vertex 55 44 19
vertex 50 44 28
endloop
endfacet
facet normal 0.58 0.58 0.58
outer loop
vertex 55 40 27
vertex 60 40 22
vertex 60 44 18
endloop
endfacet
facet normal 0.09 0.89 0.45
outer loop
vertex 55 40 27
vertex 60 44 18
vertex 55 44 19
endloop
endfacet
facet normal 0.00 0.71 0.71
outer loop
vertex 60 40 22
vertex 65 40 22
vertex 65 44 18
endloop
endfacet
facet normal 0.00 0.71 0.71
outer loop
vertex 60 40 22
vertex 65 44 18
vertex 60 44 18
endloop
endfacet
facet normal -0.11 0.83 0.55
outer loop
vertex 65 40 22
vertex 70 40 23
vertex 70 44 17
endloop
endfacet
facet normal 0.14 0.70 0.70
outer loop
vertex 65 40 22
vertex 70 44 17
vertex 65 44 18
endloop
endfacet
facet normal -0.24 0.89 0.39
outer loop
vertex 70 40 23
vertex 75 40 26
vertex 75 44 17
endloop
endfacet
facet normal 0.00 0.83 0.55
outer loop
vertex 70 40 23
vertex 75 44 17
vertex 70 44 17
endloop
endfacet
facet normal 0.29 0.83 0.48
outer loop
vertex 75 40 26
vertex 80 40 23
vertex 80 44 16
endloop
endfacet
facet normal 0.08 0.91 0.40
outer loop
vertex 75 40 26
vertex 80 44 16
vertex 75 44 17
endloop
endfacet
facet normal 0.45 0.70 0.56
outer loop
vertex 80 40 23
vertex 85 40 19
vertex 85 44 14
endloop
endfacet
facet normal 0.19 0.85 0.49
outer loop
vertex 80 40 23
vertex 85 44 14
vertex 80 44 16
endloop
endfacet
facet normal 0.27 0.68 0.68
outer loop
vertex 85 40 19
vertex 90 40 17
vertex 90 44 13
endloop
endfacet
facet normal 0.12 0.77 0.62
outer loop
vertex 85 40 19
vertex 90 44 13
vertex 85 44 14
endloop
endfacet
facet normal 0.30 0.57 0.76
outer loop
vertex 90 40 17
vertex 95 40 15
vertex 95 44 12
endloop
endfacet
facet normal 0.14 0.70 0.70
outer loop
vertex 90 40 17
vertex 95 44 12
vertex 90 44 13
endloop
endfacet
facet normal 0.34 0.42 0.84
outer loop
vertex 95 40 15
vertex 100 40 13
vertex 100 44 11
endloop
endfacet
facet normal 0.16 0.59 0.79
outer loop
vertex 95 40 15
vertex 100 44 11
vertex 95 44 12
endloop
endfacet
facet normal 0.50 0.21 0.84
outer loop
vertex 100 40 13
vertex 105 40 10
vertex 105 44 9
endloop
endfacet
facet normal 0.34 0.42 0.84
outer loop
vertex 100 40 13
vertex 105 44 9
vertex 100 44 11
endloop
endfacet
facet normal 0.00 0.45 0.89
outer loop
vertex 105 40 10
vertex 110 40 10
vertex 110 44 8
endloop
endfacet
facet normal 0.19 0.24 0.95
outer loop
vertex 105 40 10
vertex 110 44 8
vertex 105 44 9
endloop
endfacet
facet normal 0.00 0.00 1.00
outer loop
vertex 0 44 7
vertex 5 44 7
vertex 5 48 7
endloop
endfacet
facet normal -0.19 0.24 0.95
outer loop
vertex 0 44 7
vertex 5 48 7
vertex 0 48 6
endloop
endfacet
facet normal 0.00 0.00 1.00
outer loop
vertex 5 44 7
vertex 10 44 7
vertex 10 48 7
endloop
endfacet
facet normal 0.00 0.00 1.00
outer loop
vertex 5 44 7
vertex 10 48 7
vertex 5 48 7
endloop
endfacet
facet normal 0.00 -0.24 0.97
outer loop
vertex 10 44 7
vertex 15 44 7
vertex 15 48 8
endloop
endfacet
facet normal -0.20 0.00 0.98
outer loop
vertex 10 44 7
vertex 15 48 8
vertex 10 48 7
endloop
endfacet
facet normal -0.20 0.00 0.98
outer loop
vertex 15 44 7
vertex 20 44 8
vertex 20 48 8
endloop
endfacet
facet normal 0.00 -0.24 0.97
outer loop
vertex 15 44 7
vertex 20 48 8
vertex 15 48 8
endloop
endfacet
facet normal -0.20 0.00 0.98
outer loop
vertex 20 44 8
vertex 25 44 9
vertex 25 48 9
endloop
endfacet
facet normal -0.20 0.00 0.98
outer loop
vertex 20 44 8
vertex 25 48 9
vertex 20 48 8
endloop
endfacet
facet normal -0.51 0.00 0.86
outer loop
vertex 25 44 9
vertex 30 44 12
vertex 30 48 12
endloop
endfacet
facet normal -0.51 0.00 0.86
outer loop
vertex 25 44 9
vertex 30 48 12
vertex 25 48 9
endloop
endfacet
facet normal -0.76 -0.16 0.63
outer loop
vertex 30 44 12
vertex 35 44 18
vertex 35 48 19
endloop
endfacet
facet normal -0.81 0.00 0.58
outer loop
vertex 30 44 12
vertex 35 48 19
vertex 30 48 12
endloop
endfacet
facet normal -0.94 0.21 0.28
outer loop
vertex 35 44 18
vertex 40 44 35
vertex 40 48 32
endloop
endfacet
facet normal -0.93 -0.09 0.36
outer loop
vertex 35 44 18
vertex 40 48 32
vertex 35 48 19
endloop
endfacet
facet normal -0.71 0.00 0.71
outer loop
vertex 40 44 35
vertex 45 44 40
vertex 45 48 40
endloop
endfacet
facet normal -0.79 0.37 0.49
outer loop
vertex 40 44 35
vertex 45 48 40
vertex 40 48 32
endloop
endfacet
facet normal 0.91 -0.19 0.38
outer loop
vertex 45 44 40
vertex 50 44 28
vertex 50 48 30
endloop
endfacet
facet normal 0.89 0.00 0.45
outer loop
vertex 45 44 40
vertex 50 48 30
vertex 45 48 40
endloop
endfacet
facet normal 0.85 -0.24 0.47
outer loop
vertex 50 44 28
vertex 55 44 19
vertex 55 48 21
endloop
endfacet
facet normal 0.85 -0.24 0.47
outer loop
vertex 50 44 28
vertex 55 48 21
vertex 50 48 30
endloop
endfacet
facet normal 0.20 0.00 0.98
outer loop
vertex 55 44 19
vertex 60 44 18
vertex 60 48 18
endloop
endfacet
facet normal 0.47 -0.39 0.79
outer loop
vertex 55 44 19
vertex 60 48 18
vertex 55 48 21
endloop
endfacet
facet normal 0.00 0.45 0.89
outer loop
vertex 60 44 18
vertex 65 44 18
vertex 65 48 16
endloop
endfacet
facet normal 0.37 0.00 0.93
outer loop
vertex 60 44 18
vertex 65 48 16
vertex 60 48 18
endloop
endfacet
facet normal 0.18 0.44 0.88
outer loop
vertex 65 44 18
vertex 70 44 17
vertex 70 48 15
endloop
endfacet
facet normal 0.18 0.44 0.88
outer loop
vertex 65 44 18
vertex 70 48 15
vertex 65 48 16
endloop
endfacet
facet normal 0.00 0.60 0.80
outer loop
vertex 70 44 17
vertex 75 44 17
vertex 75 48 14
endloop
endfacet
facet normal 0.18 0.44 0.88
outer loop
vertex 70 44 17
vertex 75 48 14
vertex 70 48 15
endloop
endfacet
facet normal 0.20 0.00 0.98
outer loop
vertex 75 44 17
vertex 80 44 16
vertex 80 48 16
endloop
endfacet
facet normal -0.30 0.57 0.76
outer loop
vertex 75 44 17
vertex 80 48 16
vertex 75 48 14
endloop
endfacet
facet normal 0.37 0.00 0.93
outer loop
vertex 80 44 16
vertex 85 44 14
vertex 85 48 14
endloop
endfacet
facet normal 0.37 0.00 0.93
outer loop
vertex 80 44 16
vertex 85 48 14
vertex 80 48 16
endloop
endfacet
facet normal 0.20 0.00 0.98
outer loop
vertex 85 44 14
vertex 90 44 13
vertex 90 48 13
endloop
endfacet
facet normal 0.20 0.00 0.98
outer loop
vertex 85 44 14
vertex 90 48 13
vertex 85 48 14
endloop
endfacet
facet normal 0.19 -0.24 0.95
outer loop
vertex 90 44 13
vertex 95 44 12
vertex 95 48 13
endloop
endfacet
facet normal 0.00 0.00 1.00
outer loop
vertex 90 44 13
vertex 95 48 13
vertex 90 48 13
endloop
endfacet
facet normal 0.19 0.24 0.95
outer loop
vertex 95 44 12
vertex 100 44 11
vertex 100 48 10
endloop
endfacet
facet normal 0.50 -0.21 0.84
outer loop
vertex 95 44 12
vertex 100 48 10
vertex 95 48 13
endloop
endfacet
facet normal 0.36 0.23 0.90
outer loop
vertex 100 44 11
vertex 105 44 9
vertex 105 48 8
endloop
endfacet
facet normal 0.36 0.23 0.90
outer loop
vertex 100 44 11
vertex 105 48 8
vertex 100 48 10
endloop
endfacet
facet normal 0.19 0.24 0.95
outer loop
vertex 105 44 9
vertex 110 44 8
vertex 110 48 7
endloop
endfacet
facet normal 0.19 0.24 0.95
outer loop
vertex 105 44 9
vertex 110 48 7
vertex 105 48 8
endloop
endfacet
facet normal -0.20 0.00 0.98
outer loop
vertex 0 48 6
vertex 5 48 7
vertex 5 52 7
endloop
endfacet
facet normal 0.00 -0.24 0.97
outer loop
vertex 0 48 6
vertex 5 52 7
vertex 0 52 7
endloop
endfacet
facet normal 0.00 0.00 1.00
outer loop
vertex 5 48 7
vertex 10 48 7
vertex 10 52 7
endloop
endfacet
facet normal 0.00 0.00 1.00
outer loop
vertex 5 48 7
vertex 10 52 7
vertex 5 52 7
endloop
endfacet
facet normal -0.19 0.24 0.95
outer loop
vertex 10 48 7
vertex 15 48 8
vertex 15 52 7
endloop
endfacet
facet normal 0.00 0.00 1.00
outer loop
vertex 10 48 7
vertex 15 52 7
vertex 10 52 7
endloop
endfacet
facet normal 0.00 0.00 1.00
outer loop
vertex 15 48 8
vertex 20 48 8
vertex 20 52 8
endloop
endfacet
facet normal -0.19 0.24 0.95
outer loop
vertex 15 48 8
vertex 20 52 8
vertex 15 52 7
endloop
endfacet
facet normal -0.20 0.00 0.98
outer loop
vertex 20 48 8
vertex 25 48 9
vertex 25 52 9
endloop
endfacet
facet normal -0.20 0.00 0.98
outer loop
vertex 20 48 8
vertex 25 52 9
vertex 20 52 8
endloop
endfacet
facet normal -0.50 0.21 0.84
outer loop
vertex 25 48 9
vertex 30 48 12
vertex 30 52 11
endloop
endfacet
facet normal -0.37 0.00 0.93
outer loop
vertex 25 48 9
vertex 30 52 11
vertex 25 52 9
endloop
endfacet
facet normal -0.81 0.14 0.58
outer loop
vertex 30 48 12
vertex 35 48 19
vertex 35 52 18
endloop
endfacet
facet normal -0.81 0.14 0.58
outer loop
vertex 30 48 12
vertex 35 52 18
vertex 30 52 11
endloop
endfacet
facet normal -0.93 0.09 0.36
outer loop
vertex 35 48 19
vertex 40 48 32
vertex 40 52 31
endloop
endfacet
facet normal -0.93 0.09 0.36
outer loop
vertex 35 48 19
vertex 40 52 31
vertex 35 52 18
endloop
endfacet
facet normal -0.85 0.00 0.53
outer loop
vertex 40 48 32
vertex 45 48 40
vertex 45 52 40
endloop
endfacet
facet normal -0.87 0.12 0.48
outer loop
vertex 40 48 32
vertex 45 52 40
vertex 40 52 31
endloop
endfacet
facet normal 0.89 0.11 0.44
outer loop
vertex 45 48 40
vertex 50 48 30
vertex 50 52 29
endloop
endfacet
facet normal 0.91 0.00 0.41
outer loop
vertex 45 48 40
vertex 50 52 29
vertex 45 52 40
endloop
endfacet
facet normal 0.85 -0.24 0.47
outer loop
vertex 50 48 30
vertex 55 48 21
vertex 55 52 23
endloop
endfacet
facet normal 0.76 0.16 0.63
outer loop
vertex 50 48 30
vertex 55 52 23
vertex 50 52 29
endloop
endfacet
facet normal 0.47 -0.39 0.79
outer loop
vertex 55 48 21
vertex 60 48 18
vertex 60 52 20
endloop
endfacet
facet normal 0.47 -0.39 0.79
outer loop
vertex 55 48 21
vertex 60 52 20
vertex 55 52 23
endloop
endfacet
facet normal 0.34 -0.42 0.84
outer loop
vertex 60 48 18
vertex 65 48 16
vertex 65 52 18
endloop
endfacet
facet normal 0.34 -0.42 0.84
outer loop
vertex 60 48 18
vertex 65 52 18
vertex 60 52 20
endloop
endfacet
facet normal 0.19 -0.24 0.95
outer loop
vertex 65 48 16
vertex 70 48 15
vertex 70 52 16
endloop
endfacet
facet normal 0.34 -0.42 0.84
outer loop
vertex 65 48 16
vertex 70 52 16
vertex 65 52 18
endloop
endfacet
facet normal 0.19 -0.24 0.95
outer loop
vertex 70 48 15
vertex 75 48 14
vertex 75 52 15
endloop
endfacet
facet normal 0.19 -0.24 0.95
outer loop
vertex 70 48 15
vertex 75 52 15
vertex 70 52 16
endloop
endfacet
facet normal -0.34 0.42 0.84
outer loop
vertex 75 48 14
vertex 80 48 16
vertex 80 52 14
endloop
endfacet
facet normal 0.19 -0.24 0.95
outer loop
vertex 75 48 14
vertex 80 52 14
vertex 75 52 15
endloop
endfacet
facet normal 0.30 0.57 0.76
outer loop
vertex 80 48 16
vertex 85 48 14
vertex 85 52 11
endloop
endfacet
facet normal 0.47 0.39 0.79
outer loop
vertex 80 48 16
vertex 85 52 11
vertex 80 52 14
endloop
endfacet
facet normal 0.20 0.00 0.98
outer loop
vertex 85 48 14
vertex 90 48 13
vertex 90 52 13
endloop
endfacet
facet normal -0.30 0.57 0.76
outer loop
vertex 85 48 14
vertex 90 52 13
vertex 85 52 11
endloop
endfacet
facet normal 0.00 0.45 0.89
outer loop
vertex 90 48 13
vertex 95 48 13
vertex 95 52 11
endloop
endfacet
facet normal 0.37 0.00 0.93
outer loop
vertex 90 48 13
vertex 95 52 11
vertex 90 52 13
endloop
endfacet
facet normal 0.51 0.00 0.86
outer loop
vertex 95 48 13
vertex 100 48 10
vertex 100 52 10
endloop
endfacet
facet normal 0.18 0.44 0.88
outer loop
vertex 95 48 13
vertex 100 52 10
vertex 95 52 11
endloop
endfacet
facet normal 0.36 -0.23 0.90
outer loop
vertex 100 48 10
vertex 105 48 8
vertex 105 52 9
endloop
endfacet
facet normal 0.20 0.00 0.98
outer loop
vertex 100 48 10
vertex 105 52 9
vertex 100 52 10
endloop
endfacet
facet normal 0.19 -0.24 0.95
outer loop
vertex 105 48 8
vertex 110 48 7
vertex 110 52 8
endloop
endfacet
facet normal 0.19 -0.24 0.95
outer loop
vertex 105 48 8
vertex 110 52 8
vertex 105 52 9
endloop
endfacet
facet normal 0.00 0.00 1.00
outer loop
vertex 0 52 7
vertex 5 52 7
vertex 5 56 7
endloop
endfacet
facet normal 0.19 -0.24 0.95
outer loop
vertex 0 52 7
vertex 5 56 7
vertex 0 56 8
endloop
endfacet
facet normal 0.00 -0.24 0.97
outer loop
vertex 5 52 7
vertex 10 52 7
vertex 10 56 8
endloop
endfacet
facet normal -0.20 0.00 0.98
outer loop
vertex 5 52 7
vertex 10 56 8
vertex 5 56 7
endloop
endfacet
facet normal 0.00 0.00 1.00
outer loop
vertex 10 52 7
vertex 15 52 7
vertex 15 56 7
endloop
endfacet
facet normal 0.19 -0.24 0.95
outer loop
vertex 10 52 7
vertex 15 56 7
vertex 10 56 8
endloop
endfacet
facet normal -0.18 -0.44 0.88
outer loop
vertex 15 52 7
vertex 20 52 8
vertex 20 56 10
endloop
endfacet
facet normal -0.51 0.00 0.86
outer loop
vertex 15 52 7
vertex 20 56 10
vertex 15 56 7
endloop
endfacet
facet normal -0.19 -0.24 0.95
outer loop
vertex 20 52 8
vertex 25 52 9
vertex 25 56 10
endloop
endfacet
facet normal 0.00 -0.45 0.89
outer loop
vertex 20 52 8
vertex 25 56 10
vertex 20 56 10
endloop
endfacet
facet normal -0.30 -0.57 0.76
outer loop
vertex 25 52 9
vertex 30 52 11
vertex 30 56 14
endloop
endfacet
facet normal -0.61 -0.19 0.77
outer loop
vertex 25 52 9
vertex 30 56 14
vertex 25 56 10
endloop
endfacet
facet normal -0.78 -0.28 0.56
outer loop
vertex 30 52 11
vertex 35 52 18
vertex 35 56 20
endloop
endfacet
facet normal -0.69 -0.43 0.58
outer loop
vertex 30 52 11
vertex 35 56 20
vertex 30 56 14
endloop
endfacet
facet normal -0.92 -0.18 0.35
outer loop
vertex 35 52 18
vertex 40 52 31
vertex 40 56 33
endloop
endfacet
facet normal -0.92 -0.18 0.35
outer loop
vertex 35 52 18
vertex 40 56 33
vertex 35 56 20
endloop
endfacet
facet normal -0.87 0.00 0.49
outer loop
vertex 40 52 31
vertex 45 52 40
vertex 45 56 40
endloop
endfacet
facet normal -0.78 -0.28 0.56
outer loop
vertex 40 52 31
vertex 45 56 40
vertex 40 56 33
endloop
endfacet
facet normal 0.81 -0.46 0.37
outer loop
vertex 45 52 40
vertex 50 52 29
vertex 50 56 34
endloop
endfacet
facet normal 0.77 0.00 0.64
outer loop
vertex 45 52 40
vertex 50 56 34
vertex 45 56 40
endloop
endfacet
facet normal 0.73 0.30 0.61
outer loop
vertex 50 52 29
vertex 55 52 23
vertex 55 56 21
endloop
endfacet
facet normal 0.85 -0.41 0.33
outer loop
vertex 50 52 29
vertex 55 56 21
vertex 50 56 34
endloop
endfacet
facet normal 0.43 0.54 0.72
outer loop
vertex 55 52 23
vertex 60 52 20
vertex 60 56 17
endloop
endfacet
facet normal 0.58 0.36 0.73
outer loop
vertex 55 52 23
vertex 60 56 17
vertex 55 56 21
endloop
endfacet
facet normal 0.27 0.68 0.68
outer loop
vertex 60 52 20
vertex 65 52 18
vertex 65 56 14
endloop
endfacet
facet normal 0.43 0.54 0.72
outer loop
vertex 60 52 20
vertex 65 56 14
vertex 60 56 17
endloop
endfacet
facet normal 0.36 -0.23 0.90
outer loop
vertex 65 52 18
vertex 70 52 16
vertex 70 56 17
endloop
endfacet
facet normal -0.39 0.65 0.65
outer loop
vertex 65 52 18
vertex 70 56 17
vertex 65 56 14
endloop
endfacet
facet normal 0.16 -0.59 0.79
outer loop
vertex 70 52 16
vertex 75 52 15
vertex 75 56 18
endloop
endfacet
facet normal -0.19 -0.24 0.95
outer loop
vertex 70 52 16
vertex 75 56 18
vertex 70 56 17
endloop
endfacet
facet normal 0.20 0.00 0.98
outer loop
vertex 75 52 15
vertex 80 52 14
vertex 80 56 14
endloop
endfacet
facet normal 0.54 -0.51 0.67
outer loop
vertex 75 52 15
vertex 80 56 14
vertex 75 56 18
endloop
endfacet
facet normal 0.47 -0.39 0.79
outer loop
vertex 80 52 14
vertex 85 52 11
vertex 85 56 13
endloop
endfacet
facet normal 0.20 0.00 0.98
outer loop
vertex 80 52 14
vertex 85 56 13
vertex 80 56 14
endloop
endfacet
facet normal -0.34 0.42 0.84
outer loop
vertex 85 52 11
vertex 90 52 13
vertex 90 56 11
endloop
endfacet
facet normal 0.34 -0.42 0.84
outer loop
vertex 85 52 11
vertex 90 56 11
vertex 85 56 13
endloop
endfacet
facet normal 0.37 0.00 0.93
outer loop
vertex 90 52 13
vertex 95 52 11
vertex 95 56 11
endloop
endfacet
facet normal 0.00 0.45 0.89
outer loop
vertex 90 52 13
vertex 95 56 11
vertex 90 56 11
endloop
endfacet
facet normal 0.18 -0.44 0.88
outer loop
vertex 95 52 11
vertex 100 52 10
vertex 100 56 12
endloop
endfacet
facet normal -0.20 0.00 0.98
outer loop
vertex 95 52 11
vertex 100 56 12
vertex 95 56 11
endloop
endfacet
facet normal 0.19 0.24 0.95
outer loop
vertex 100 52 10
vertex 105 52 9
vertex 105 56 8
endloop
endfacet
facet normal 0.58 -0.36 0.73
outer loop
vertex 100 52 10
vertex 105 56 8
vertex 100 56 12
endloop
endfacet
facet normal 0.19 -0.24 0.95
outer loop
vertex 105 52 9
vertex 110 52 8
vertex 110 56 9
endloop
endfacet
facet normal -0.19 0.24 0.95
outer loop
vertex 105 52 9
vertex 110 56 9
vertex 105 56 8
endloop
endfacet
facet normal 0.19 0.24 0.95
outer loop
vertex 0 56 8
vertex 5 56 7
vertex 5 60 6
endloop
endfacet
facet normal 0.00 0.45 0.89
outer loop
vertex 0 56 8
vertex 5 60 6
vertex 0 60 6
endloop
endfacet
facet normal -0.19 0.24 0.95
outer loop
vertex 5 56 7
vertex 10 56 8
vertex 10 60 7
endloop
endfacet
facet normal -0.19 0.24 0.95
outer loop
vertex 5 56 7
vertex 10 60 7
vertex 5 60 6
endloop
endfacet
facet normal 0.20 0.00 0.98
outer loop
vertex 10 56 8
vertex 15 56 7
vertex 15 60 7
endloop
endfacet
facet normal 0.00 0.24 0.97
outer loop
vertex 10 56 8
vertex 15 60 7
vertex 10 60 7
endloop
endfacet
facet normal -0.47 0.39 0.79
outer loop
vertex 15 56 7
vertex 20 56 10
vertex 20 60 8
endloop
endfacet
facet normal -0.20 0.00 0.98
outer loop
vertex 15 56 7
vertex 20 60 8
vertex 15 60 7
endloop
endfacet
facet normal 0.00 0.24 0.97
outer loop
vertex 20 56 10
vertex 25 56 10
vertex 25 60 9
endloop
endfacet
facet normal -0.18 0.44 0.88
outer loop
vertex 20 56 10
vertex 25 60 9
vertex 20 60 8
endloop
endfacet
facet normal -0.58 0.36 0.73
outer loop
vertex 25 56 10
vertex 30 56 14
vertex 30 60 12
endloop
endfacet
facet normal -0.50 0.21 0.84
outer loop
vertex 25 56 10
vertex 30 60 12
vertex 25 60 9
endloop
endfacet
facet normal -0.76 0.16 0.63
outer loop
vertex 30 56 14
vertex 35 56 20
vertex 35 60 19
endloop
endfacet
facet normal -0.78 0.28 0.56
outer loop
vertex 30 56 14
vertex 35 60 19
vertex 30 60 12
endloop
endfacet
facet normal -0.93 -0.09 0.36
outer loop
vertex 35 56 20
vertex 40 56 33
vertex 40 60 34
endloop
endfacet
facet normal -0.95 0.08 0.32
outer loop
vertex 35 56 20
vertex 40 60 34
vertex 35 60 19
endloop
endfacet
facet normal -0.81 0.00 0.58
outer loop
vertex 40 56 33
vertex 45 56 40
vertex 45 60 40
endloop
endfacet
facet normal -0.76 -0.16 0.63
outer loop
vertex 40 56 33
vertex 45 60 40
vertex 40 60 34
endloop
endfacet
facet normal 0.60 0.62 0.50
outer loop
vertex 45 56 40
vertex 50 56 34
vertex 50 60 29
endloop
endfacet
facet normal 0.91 0.00 0.41
outer loop
vertex 45 56 40
vertex 50 60 29
vertex 45 60 40
endloop
endfacet
facet normal 0.93 0.00 0.36
outer loop
vertex 50 56 34
vertex 55 56 21
vertex 55 60 21
endloop
endfacet
facet normal 0.71 0.55 0.44
outer loop
vertex 50 56 34
vertex 55 60 21
vertex 50 60 29
endloop
endfacet
facet normal 0.58 -0.36 0.73
outer loop
vertex 55 56 21
vertex 60 56 17
vertex 60 60 19
endloop
endfacet
facet normal 0.37 0.00 0.93
outer loop
vertex 55 56 21
vertex 60 60 19
vertex 55 60 21
endloop
endfacet
facet normal 0.50 0.21 0.84
outer loop
vertex 60 56 17
vertex 65 56 14
vertex 65 60 13
endloop
endfacet
facet normal 0.73 -0.30 0.61
outer loop
vertex 60 56 17
vertex 65 60 13
vertex 60 60 19
endloop
endfacet
facet normal -0.50 0.21 0.84
outer loop
vertex 65 56 14
vertex 70 56 17
vertex 70 60 16
endloop
endfacet
facet normal -0.50 0.21 0.84
outer loop
vertex 65 56 14
vertex 70 60 16
vertex 65 60 13
endloop
endfacet
facet normal -0.12 0.77 0.62
outer loop
vertex 70 56 17
vertex 75 56 18
vertex 75 60 13
endloop
endfacet
facet normal 0.50 0.21 0.84
outer loop
vertex 70 56 17
vertex 75 60 13
vertex 70 60 16
endloop
endfacet
facet normal 0.61 0.19 0.77
outer loop
vertex 75 56 18
vertex 80 56 14
vertex 80 60 13
endloop
endfacet
facet normal 0.00 0.78 0.62
outer loop
vertex 75 56 18
vertex 80 60 13
vertex 75 60 13
endloop
endfacet
facet normal 0.19 0.24 0.95
outer loop
vertex 80 56 14
vertex 85 56 13
vertex 85 60 12
endloop
endfacet
facet normal 0.19 0.24 0.95
outer loop
vertex 80 56 14
vertex 85 60 12
vertex 80 60 13
endloop
endfacet
facet normal 0.37 0.00 0.93
outer loop
vertex 85 56 13
vertex 90 56 11
vertex 90 60 11
endloop
endfacet
facet normal 0.19 0.24 0.95
outer loop
vertex 85 56 13
vertex 90 60 11
vertex 85 60 12
endloop
endfacet
facet normal 0.00 0.24 0.97
outer loop
vertex 90 56 11
vertex 95 56 11
vertex 95 60 10
endloop
endfacet
facet normal 0.20 0.00 0.98
outer loop
vertex 90 56 11
vertex 95 60 10
vertex 90 60 11
endloop
endfacet
facet normal -0.18 0.44 0.88
outer loop
vertex 95 56 11
vertex 100 56 12
vertex 100 60 10
endloop
endfacet
facet normal 0.00 0.24 0.97
outer loop
vertex 95 56 11
vertex 100 60 10
vertex 95 60 10
endloop
endfacet
facet normal 0.61 0.19 0.77
outer loop
vertex 100 56 12
vertex 105 56 8
vertex 105 60 7
endloop
endfacet
facet normal 0.47 0.39 0.79
outer loop
vertex 100 56 12
vertex 105 60 7
vertex 100 60 10
endloop
endfacet
facet normal -0.18 0.44 0.88
outer loop
vertex 105 56 8
vertex 110 56 9
vertex 110 60 7
endloop
endfacet
facet normal 0.00 0.24 0.97
outer loop
vertex 105 56 8
vertex 110 60 7
vertex 105 60 7
endloop
endfacet
facet normal 0.00 -0.60 0.80
outer loop
vertex 0 60 6
vertex 5 60 6
vertex 5 64 9
endloop
endfacet
facet normal -0.18 -0.44 0.88
outer loop
vertex 0 60 6
vertex 5 64 9
vertex 0 64 8
endloop
endfacet
facet normal -0.16 -0.59 0.79
outer loop
vertex 5 60 6
vertex 10 60 7
vertex 10 64 10
endloop
endfacet
facet normal -0.16 -0.59 0.79
outer loop
vertex 5 60 6
vertex 10 64 10
vertex 5 64 9
endloop
endfacet
facet normal 0.00 -0.78 0.62
outer loop
vertex 10 60 7
vertex 15 60 7
vertex 15 64 12
endloop
endfacet
facet normal -0.30 -0.57 0.76
outer loop
vertex 10 60 7
vertex 15 64 12
vertex 10 64 10
endloop
endfacet
facet normal -0.14 -0.70 0.70
outer loop
vertex 15 60 7
vertex 20 60 8
vertex 20 64 12
endloop
endfacet
facet normal 0.00 -0.78 0.62
outer loop
vertex 15 60 7
vertex 20 64 12
vertex 15 64 12
endloop
endfacet
facet normal -0.11 -0.83 0.55
outer loop
vertex 20 60 8
vertex 25 60 9
vertex 25 64 15
endloop
endfacet
facet normal -0.39 -0.65 0.65
outer loop
vertex 20 60 8
vertex 25 64 15
vertex 20 64 12
endloop
endfacet
facet normal -0.32 -0.79 0.53
outer loop
vertex 25 60 9
vertex 30 60 12
vertex 30 64 18
endloop
endfacet
facet normal -0.32 -0.79 0.53
outer loop
vertex 25 60 9
vertex 30 64 18
vertex 25 64 15
endloop
endfacet
facet normal -0.53 -0.76 0.38
outer loop
vertex 30 60 12
vertex 35 60 19
vertex 35 64 27
endloop
endfacet
facet normal -0.71 -0.59 0.39
outer loop
vertex 30 60 12
vertex 35 64 27
vertex 30 64 18
endloop
endfacet
facet normal -0.86 -0.43 0.29
outer loop
vertex 35 60 19
vertex 40 60 34
vertex 40 64 40
endloop
endfacet
facet normal -0.76 -0.58 0.29
outer loop
vertex 35 60 19
vertex 40 64 40
vertex 35 64 27
endloop
endfacet
facet normal -0.69 0.43 0.58
outer loop
vertex 40 60 34
vertex 45 60 40
vertex 45 64 37
endloop
endfacet
facet normal 0.32 -0.79 0.53
outer loop
vertex 40 60 34
vertex 45 64 37
vertex 40 64 40
endloop
endfacet
facet normal 0.91 0.10 0.41
outer loop
vertex 45 60 40
vertex 50 60 29
vertex 50 64 28
endloop
endfacet
facet normal 0.82 0.34 0.46
outer loop
vertex 45 60 40
vertex 50 64 28
vertex 45 64 37
endloop
endfacet
facet normal 0.85 0.00 0.53
outer loop
vertex 50 60 29
vertex 55 60 21
vertex 55 64 21
endloop
endfacet
facet normal 0.81 0.14 0.58
outer loop
vertex 50 60 29
vertex 55 64 21
vertex 50 64 28
endloop
endfacet
facet normal 0.27 -0.68 0.68
outer loop
vertex 55 60 21
vertex 60 60 19
vertex 60 64 23
endloop
endfacet
facet normal -0.37 0.00 0.93
outer loop
vertex 55 60 21
vertex 60 64 23
vertex 55 64 21
endloop
endfacet
facet normal 0.44 -0.82 0.37
outer loop
vertex 60 60 19
vertex 65 60 13
vertex 65 64 22
endloop
endfacet
facet normal 0.14 -0.70 0.70
outer loop
vertex 60 60 19
vertex 65 64 22
vertex 60 64 23
endloop
endfacet
facet normal -0.32 -0.79 0.53
outer loop
vertex 65 60 13
vertex 70 60 16
vertex 70 64 22
endloop
endfacet
facet normal 0.00 -0.91 0.41
outer loop
vertex 65 60 13
vertex 70 64 22
vertex 65 64 22
endloop
endfacet
facet normal 0.19 -0.93 0.31
outer loop
vertex 70 60 16
vertex 75 60 13
vertex 75 64 25
endloop
endfacet
facet normal -0.32 -0.79 0.53
outer loop
vertex 70 60 16
vertex 75 64 25
vertex 70 64 22
endloop
endfacet
facet normal 0.00 -0.89 0.45
outer loop
vertex 75 60 13
vertex 80 60 13
vertex 80 64 21
endloop
endfacet
facet normal 0.25 -0.92 0.31
outer loop
vertex 75 60 13
vertex 80 64 21
vertex 75 64 25
endloop
endfacet
facet normal 0.14 -0.70 0.70
outer loop
vertex 80 60 13
vertex 85 60 12
vertex 85 64 16
endloop
endfacet
facet normal 0.41 -0.82 0.41
outer loop
vertex 80 60 13
vertex 85 64 16
vertex 80 64 21
endloop
endfacet
facet normal 0.14 -0.70 0.70
outer loop
vertex 85 60 12
vertex 90 60 11
vertex 90 64 15
endloop
endfacet
facet normal 0.14 -0.70 0.70
outer loop
vertex 85 60 12
vertex 90 64 15
vertex 85 64 16
endloop
endfacet
facet normal 0.18 -0.44 0.88
outer loop
vertex 90 60 11
vertex 95 60 10
vertex 95 64 12
endloop
endfacet
facet normal 0.39 -0.65 0.65
outer loop
vertex 90 60 11
vertex 95 64 12
vertex 90 64 15
endloop
endfacet
facet normal 0.00 -0.24 0.97
outer loop
vertex 95 60 10
vertex 100 60 10
vertex 100 64 11
endloop
endfacet
facet normal 0.18 -0.44 0.88
outer loop
vertex 95 60 10
vertex 100 64 11
vertex 95 64 12
endloop
endfacet
facet normal 0.47 -0.39 0.79
outer loop
vertex 100 60 10
vertex 105 60 7
vertex 105 64 9
endloop
endfacet
facet normal 0.36 -0.23 0.90
outer loop
vertex 100 60 10
vertex 105 64 9
vertex 100 64 11
endloop
endfacet
facet normal 0.00 -0.24 0.97
outer loop
vertex 105 60 7
vertex 110 60 7
vertex 110 64 8
endloop
endfacet
facet normal 0.18 -0.44 0.88
outer loop
vertex 105 60 7
vertex 110 64 8
vertex 105 64 9
endloop
endfacet
facet normal -0.18 0.44 0.88
outer loop
vertex 0 64 8
vertex 5 64 9
vertex 5 68 7
endloop
endfacet
facet normal -0.18 0.44 0.88
outer loop
vertex 0 64 8
vertex 5 68 7
vertex 0 68 6
endloop
endfacet
facet normal -0.16 0.59 0.79
outer loop
vertex 5 64 9
vertex 10 64 10
vertex 10 68 7
endloop
endfacet
facet normal 0.00 0.45 0.89
outer loop
vertex 5 64 9
vertex 10 68 7
vertex 5 68 7
endloop
endfacet
facet normal -0.27 0.68 0.68
outer loop
vertex 10 64 10
vertex 15 64 12
vertex 15 68 8
endloop
endfacet
facet normal -0.16 0.59 0.79
outer loop
vertex 10 64 10
vertex 15 68 8
vertex 10 68 7
endloop
endfacet
facet normal 0.00 0.60 0.80
outer loop
vertex 15 64 12
vertex 20 64 12
vertex 20 68 9
endloop
endfacet
facet normal -0.14 0.70 0.70
outer loop
vertex 15 64 12
vertex 20 68 9
vertex 15 68 8
endloop
endfacet
facet normal -0.35 0.73 0.58
outer loop
vertex 20 64 12
vertex 25 64 15
vertex 25 68 10
endloop
endfacet
facet normal -0.16 0.59 0.79
outer loop
vertex 20 64 12
vertex 25 68 10
vertex 20 68 9
endloop
endfacet
facet normal -0.32 0.79 0.53
outer loop
vertex 25 64 15
vertex 30 64 18
vertex 30 68 12
endloop
endfacet
facet normal -0.24 0.76 0.61
outer loop
vertex 25 64 15
vertex 30 68 12
vertex 25 68 10
endloop
endfacet
facet normal -0.63 0.70 0.35
outer loop
vertex 30 64 18
vertex 35 64 27
vertex 35 68 19
endloop
endfacet
facet normal -0.61 0.66 0.44
outer loop
vertex 30 64 18
vertex 35 68 19
vertex 30 68 12
endloop
endfacet
facet normal -0.88 0.34 0.34
outer loop
vertex 35 64 27
vertex 40 64 40
vertex 40 68 36
endloop
endfacet
facet normal -0.84 0.49 0.25
outer loop
vertex 35 64 27
vertex 40 68 36
vertex 35 68 19
endloop
endfacet
facet normal 0.43 -0.54 0.72
outer loop
vertex 40 64 40
vertex 45 64 37
vertex 45 68 40
endloop
endfacet
facet normal -0.49 0.62 0.62
outer loop
vertex 40 64 40
vertex 45 68 40
vertex 40 68 36
endloop
endfacet
facet normal 0.75 -0.52 0.42
outer loop
vertex 45 64 37
vertex 50 64 28
vertex 50 68 33
endloop
endfacet
facet normal 0.75 -0.40 0.53
outer loop
vertex 45 64 37
vertex 50 68 33
vertex 45 68 40
endloop
endfacet
facet normal 0.75 -0.40 0.53
outer loop
vertex 50 64 28
vertex 55 64 21
vertex 55 68 24
endloop
endfacet
facet normal 0.75 -0.52 0.42
outer loop
vertex 50 64 28
vertex 55 68 24
vertex 50 68 33
endloop
endfacet
facet normal -0.34 0.42 0.84
outer loop
vertex 55 64 21
vertex 60 64 23
vertex 60 68 21
endloop
endfacet
facet normal 0.43 -0.54 0.72
outer loop
vertex 55 64 21
vertex 60 68 21
vertex 55 68 24
endloop
endfacet
facet normal 0.14 0.70 0.70
outer loop
vertex 60 64 23
vertex 65 64 22
vertex 65 68 18
endloop
endfacet
facet normal 0.47 0.39 0.79
outer loop
vertex 60 64 23
vertex 65 68 18
vertex 60 68 21
endloop
endfacet
facet normal 0.00 0.89 0.45
outer loop
vertex 65 64 22
vertex 70 64 22
vertex 70 68 14
endloop
endfacet
facet normal 0.49 0.62 0.62
outer loop
vertex 65 64 22
vertex 70 68 14
vertex 65 68 18
endloop
endfacet
facet normal -0.19 0.93 0.31
outer loop
vertex 70 64 22
vertex 75 64 25
vertex 75 68 13
endloop
endfacet
facet normal 0.09 0.89 0.45
outer loop
vertex 70 64 22
vertex 75 68 13
vertex 70 68 14
endloop
endfacet
facet normal 0.37 0.81 0.46
outer loop
vertex 75 64 25
vertex 80 64 21
vertex 80 68 14
endloop
endfacet
facet normal -0.06 0.95 0.32
outer loop
vertex 75 64 25
vertex 80 68 14
vertex 75 68 13
endloop
endfacet
facet normal 0.58 0.58 0.58
outer loop
vertex 80 64 21
vertex 85 64 16
vertex 85 68 12
endloop
endfacet
facet normal 0.19 0.85 0.49
outer loop
vertex 80 64 21
vertex 85 68 12
vertex 80 68 14
endloop
endfacet
facet normal 0.14 0.70 0.70
outer loop
vertex 85 64 16
vertex 90 64 15
vertex 90 68 11
endloop
endfacet
facet normal 0.14 0.70 0.70
outer loop
vertex 85 64 16
vertex 90 68 11
vertex 85 68 12
endloop
endfacet
facet normal 0.50 0.21 0.84
outer loop
vertex 90 64 15
vertex 95 64 12
vertex 95 68 11
endloop
endfacet
facet normal 0.00 0.71 0.71
outer loop
vertex 90 64 15
vertex 95 68 11
vertex 90 68 11
endloop
endfacet
facet normal 0.18 0.44 0.88
outer loop
vertex 95 64 12
vertex 100 64 11
vertex 100 68 9
endloop
endfacet
facet normal 0.36 0.23 0.90
outer loop
vertex 95 64 12
vertex 100 68 9
vertex 95 68 11
endloop
endfacet
facet normal 0.34 0.42 0.84
outer loop
vertex 100 64 11
vertex 105 64 9
vertex 105 68 7
endloop
endfacet
facet normal 0.34 0.42 0.84
outer loop
vertex 100 64 11
vertex 105 68 7
vertex 100 68 9
endloop
endfacet
facet normal 0.19 0.24 0.95
outer loop
vertex 105 64 9
vertex 110 64 8
vertex 110 68 7
endloop
endfacet
facet normal 0.00 0.45 0.89
outer loop
vertex 105 64 9
vertex 110 68 7
vertex 105 68 7
endloop
endfacet
facet normal -0.20 0.00 0.98
outer loop
vertex 0 68 6
vertex 5 68 7
vertex 5 72 7
endloop
endfacet
facet normal -0.20 0.00 0.98
outer loop
vertex 0 68 6
vertex 5 72 7
vertex 0 72 6
endloop
endfacet
facet normal 0.00 0.24 0.97
outer loop
vertex 5 68 7
vertex 10 68 7
vertex 10 72 6
endloop
endfacet
facet normal 0.20 0.00 0.98
outer loop
vertex 5 68 7
vertex 10 72 6
vertex 5 72 7
endloop
endfacet
facet normal -0.19 0.24 0.95
outer loop
vertex 10 68 7
vertex 15 68 8
vertex 15 72 7
endloop
endfacet
facet normal -0.19 0.24 0.95
outer loop
vertex 10 68 7
vertex 15 72 7
vertex 10 72 6
endloop
endfacet
facet normal -0.20 0.00 0.98
outer loop
vertex 15 68 8
vertex 20 68 9
vertex 20 72 9
endloop
endfacet
facet normal -0.36 0.23 0.90
outer loop
vertex 15 68 8
vertex 20 72 9
vertex 15 72 7
endloop
endfacet
facet normal -0.20 0.00 0.98
outer loop
vertex 20 68 9
vertex 25 68 10
vertex 25 72 10
endloop
endfacet
facet normal -0.20 0.00 0.98
outer loop
vertex 20 68 9
vertex 25 72 10
vertex 20 72 9
endloop
endfacet
facet normal -0.36 0.23 0.90
outer loop
vertex 25 68 10
vertex 30 68 12
vertex 30 72 11
endloop
endfacet
facet normal -0.20 0.00 0.98
outer loop
vertex 25 68 10
vertex 30 72 11
vertex 25 72 10
endloop
endfacet
facet normal -0.75 -0.40 0.53
outer loop
vertex 30 68 12
vertex 35 68 19
vertex 35 72 22
endloop
endfacet
facet normal -0.91 0.10 0.41
outer loop
vertex 30 68 12
vertex 35 72 22
vertex 30 72 11
endloop
endfacet
facet normal -0.94 -0.21 0.28
outer loop
vertex 35 68 19
vertex 40 68 36
vertex 40 72 39
endloop
endfacet
facet normal -0.94 -0.21 0.28
outer loop
vertex 35 68 19
vertex 40 72 39
vertex 35 72 22
endloop
endfacet
facet normal -0.58 0.36 0.73
outer loop
vertex 40 68 36
vertex 45 68 40
vertex 45 72 38
endloop
endfacet
facet normal 0.16 -0.59 0.79
outer loop
vertex 40 68 36
vertex 45 72 38
vertex 40 72 39
endloop
endfacet
facet normal 0.57 0.71 0.41
outer loop
vertex 45 68 40
vertex 50 68 33
vertex 50 72 26
endloop
endfacet
facet normal 0.91 0.19 0.38
outer loop
vertex 45 68 40
vertex 50 72 26
vertex 45 72 38
endloop
endfacet
facet normal 0.75 0.52 0.42
outer loop
vertex 50 68 33
vertex 55 68 24
vertex 55 72 19
endloop
endfacet
facet normal 0.57 0.71 0.41
outer loop
vertex 50 68 33
vertex 55 72 19
vertex 50 72 26
endloop
endfacet
facet normal 0.35 0.73 0.58
outer loop
vertex 55 68 24
vertex 60 68 21
vertex 60 72 16
endloop
endfacet
facet normal 0.35 0.73 0.58
outer loop
vertex 55 68 24
vertex 60 72 16
vertex 55 72 19
endloop
endfacet
facet normal 0.50 0.21 0.84
outer loop
vertex 60 68 21
vertex 65 68 18
vertex 65 72 17
endloop
endfacet
facet normal -0.12 0.77 0.62
outer loop
vertex 60 68 21
vertex 65 72 17
vertex 60 72 16
endloop
endfacet
facet normal 0.62 0.00 0.78
outer loop
vertex 65 68 18
vertex 70 68 14
vertex 70 72 14
endloop
endfacet
facet normal 0.50 0.21 0.84
outer loop
vertex 65 68 18
vertex 70 72 14
vertex 65 72 17
endloop
endfacet
facet normal 0.20 0.00 0.98
outer loop
vertex 70 68 14
vertex 75 68 13
vertex 75 72 13
endloop
endfacet
facet normal 0.20 0.00 0.98
outer loop
vertex 70 68 14
vertex 75 72 13
vertex 70 72 14
endloop
endfacet
facet normal -0.19 0.24 0.95
outer loop
vertex 75 68 13
vertex 80 68 14
vertex 80 72 13
endloop
endfacet
facet normal 0.00 0.00 1.00
outer loop
vertex 75 68 13
vertex 80 72 13
vertex 75 72 13
endloop
endfacet
facet normal 0.34 0.42 0.84
outer loop
vertex 80 68 14
vertex 85 68 12
vertex 85 72 10
endloop
endfacet
facet normal 0.50 0.21 0.84
outer loop
vertex 80 68 14
vertex 85 72 10
vertex 80 72 13
endloop
endfacet
facet normal 0.20 0.00 0.98
outer loop
vertex 85 68 12
vertex 90 68 11
vertex 90 72 11
endloop
endfacet
facet normal -0.18 0.44 0.88
outer loop
vertex 85 68 12
vertex 90 72 11
vertex 85 72 10
endloop
endfacet
facet normal 0.00 0.24 0.97
outer loop
vertex 90 68 11
vertex 95 68 11
vertex 95 72 10
endloop
endfacet
facet normal 0.20 0.00 0.98
outer loop
vertex 90 68 11
vertex 95 72 10
vertex 90 72 11
endloop
endfacet
facet normal 0.37 0.00 0.93
outer loop
vertex 95 68 11
vertex 100 68 9
vertex 100 72 9
endloop
endfacet
facet normal 0.19 0.24 0.95
outer loop
vertex 95 68 11
vertex 100 72 9
vertex 95 72 10
endloop
endfacet
facet normal 0.36 -0.23 0.90
outer loop
vertex 100 68 9
vertex 105 68 7
vertex 105 72 8
endloop
endfacet
facet normal 0.20 0.00 0.98
outer loop
vertex 100 68 9
vertex 105 72 8
vertex 100 72 9
endloop
endfacet
facet normal 0.00 -0.24 0.97
outer loop
vertex 105 68 7
vertex 110 68 7
vertex 110 72 8
endloop
endfacet
facet normal 0.00 -0.24 0.97
outer loop
vertex 105 68 7
vertex 110 72 8
vertex 105 72 8
endloop
endfacet
facet normal -0.20 0.00 0.98
outer loop
vertex 0 72 6
vertex 5 72 7
vertex 5 76 7
endloop
endfacet
facet normal -0.20 0.00 0.98
outer loop
vertex 0 72 6
vertex 5 76 7
vertex 0 76 6
endloop
endfacet
facet normal 0.19 -0.24 0.95
outer loop
vertex 5 72 7
vertex 10 72 6
vertex 10 76 7
endloop
endfacet
facet normal 0.00 0.00 1.00
outer loop
vertex 5 72 7
vertex 10 76 7
vertex 5 76 7
endloop
endfacet
facet normal -0.19 -0.24 0.95
outer loop
vertex 10 72 6
vertex 15 72 7
vertex 15 76 8
endloop
endfacet
facet normal -0.19 -0.24 0.95
outer loop
vertex 10 72 6
vertex 15 76 8
vertex 10 76 7
endloop
endfacet
facet normal -0.36 -0.23 0.90
outer loop
vertex 15 72 7
vertex 20 72 9
vertex 20 76 10
endloop
endfacet
facet normal -0.36 -0.23 0.90
outer loop
vertex 15 72 7
vertex 20 76 10
vertex 15 76 8
endloop
endfacet
facet normal -0.19 -0.24 0.95
outer loop
vertex 20 72 9
vertex 25 72 10
vertex 25 76 11
endloop
endfacet
facet normal -0.19 -0.24 0.95
outer loop
vertex 20 72 9
vertex 25 76 11
vertex 20 76 10
endloop
endfacet
facet normal -0.16 -0.59 0.79
outer loop
vertex 25 72 10
vertex 30 72 11
vertex 30 76 14
endloop
endfacet
facet normal -0.50 -0.21 0.84
outer loop
vertex 25 72 10
vertex 30 76 14
vertex 25 76 11
endloop
endfacet
facet normal -0.91 -0.10 0.41
outer loop
vertex 30 72 11
vertex 35 72 22
vertex 35 76 23
endloop
endfacet
facet normal -0.82 -0.34 0.46
outer loop
vertex 30 72 11
vertex 35 76 23
vertex 30 76 14
endloop
endfacet
facet normal -0.96 0.07 0.28
outer loop
vertex 35 72 22
vertex 40 72 39
vertex 40 76 38
endloop
endfacet
facet normal -0.95 -0.08 0.32
outer loop
vertex 35 72 22
vertex 40 76 38
vertex 35 76 23
endloop
endfacet
facet normal 0.19 -0.24 0.95
outer loop
vertex 40 72 39
vertex 45 72 38
vertex 45 76 39
endloop
endfacet
facet normal -0.19 0.24 0.95
outer loop
vertex 40 72 39
vertex 45 76 39
vertex 40 76 38
endloop
endfacet
facet normal 0.92 0.10 0.38
outer loop
vertex 45 72 38
vertex 50 72 26
vertex 50 76 25
endloop
endfacet
facet normal 0.94 -0.08 0.34
outer loop
vertex 45 72 38
vertex 50 76 25
vertex 45 76 39
endloop
endfacet
facet normal 0.78 0.28 0.56
outer loop
vertex 50 72 26
vertex 55 72 19
vertex 55 76 17
endloop
endfacet
facet normal 0.84 0.13 0.53
outer loop
vertex 50 72 26
vertex 55 76 17
vertex 50 76 25
endloop
endfacet
facet normal 0.50 0.21 0.84
outer loop
vertex 55 72 19
vertex 60 72 16
vertex 60 76 15
endloop
endfacet
facet normal 0.34 0.42 0.84
outer loop
vertex 55 72 19
vertex 60 76 15
vertex 55 76 17
endloop
endfacet
facet normal -0.16 0.59 0.79
outer loop
vertex 60 72 16
vertex 65 72 17
vertex 65 76 14
endloop
endfacet
facet normal 0.19 0.24 0.95
outer loop
vertex 60 72 16
vertex 65 76 14
vertex 60 76 15
endloop
endfacet
facet normal 0.47 -0.39 0.79
outer loop
vertex 65 72 17
vertex 70 72 14
vertex 70 76 16
endloop
endfacet
facet normal -0.30 0.57 0.76
outer loop
vertex 65 72 17
vertex 70 76 16
vertex 65 76 14
endloop
endfacet
facet normal 0.16 -0.59 0.79
outer loop
vertex 70 72 14
vertex 75 72 13
vertex 75 76 16
endloop
endfacet
facet normal 0.00 -0.45 0.89
outer loop
vertex 70 72 14
vertex 75 76 16
vertex 70 76 16
endloop
endfacet
facet normal 0.00 -0.45 0.89
outer loop
vertex 75 72 13
vertex 80 72 13
vertex 80 76 15
endloop
endfacet
facet normal 0.16 -0.59 0.79
outer loop
vertex 75 72 13
vertex 80 76 15
vertex 75 76 16
endloop
endfacet
facet normal 0.47 -0.39 0.79
outer loop
vertex 80 72 13
vertex 85 72 10
vertex 85 76 12
endloop
endfacet
facet normal 0.47 -0.39 0.79
outer loop
vertex 80 72 13
vertex 85 76 12
vertex 80 76 15
endloop
endfacet
facet normal -0.19 0.24 0.95
outer loop
vertex 85 72 10
vertex 90 72 11
vertex 90 76 10
endloop
endfacet
facet normal 0.34 -0.42 0.84
outer loop
vertex 85 72 10
vertex 90 76 10
vertex 85 76 12
endloop
endfacet
facet normal 0.19 0.24 0.95
outer loop
vertex 90 72 11
vertex 95 72 10
vertex 95 76 9
endloop
endfacet
facet normal 0.19 0.24 0.95
outer loop
vertex 90 72 11
vertex 95 76 9
vertex 90 76 10
endloop
endfacet
facet normal 0.19 -0.24 0.95
outer loop
vertex 95 72 10
vertex 100 72 9
vertex 100 76 10
endloop
endfacet
facet normal -0.19 0.24 0.95
outer loop
vertex 95 72 10
vertex 100 76 10
vertex 95 76 9
endloop
endfacet
facet normal 0.19 0.24 0.95
outer loop
vertex 100 72 9
vertex 105 72 8
vertex 105 76 7
endloop
endfacet
facet normal 0.50 -0.21 0.84
outer loop
vertex 100 72 9
vertex 105 76 7
vertex 100 76 10
endloop
endfacet
facet normal 0.00 0.24 0.97
outer loop
vertex 105 72 8
vertex 110 72 8
vertex 110 76 7
endloop
endfacet
facet normal 0.00 0.24 0.97
outer loop
vertex 105 72 8
vertex 110 76 7
vertex 105 76 7
endloop
endfacet
facet normal -0.16 -0.59 0.79
outer loop
vertex 0 76 6
vertex 5 76 7
vertex 5 80 10
endloop
endfacet
facet normal -0.16 -0.59 0.79
outer loop
vertex 0 76 6
vertex 5 80 10
vertex 0 80 9
endloop
endfacet
facet normal 0.00 -0.78 0.62
outer loop
vertex 5 76 7
vertex 10 76 7
vertex 10 80 12
endloop
endfacet
facet normal -0.30 -0.57 0.76
outer loop
vertex 5 76 7
vertex 10 80 12
vertex 5 80 10
endloop
endfacet
facet normal -0.12 -0.77 0.62
outer loop
vertex 10 76 7
vertex 15 76 8
vertex 15 80 13
endloop
endfacet
facet normal -0.12 -0.77 0.62
outer loop
vertex 10 76 7
vertex 15 80 13
vertex 10 80 12
endloop
endfacet
facet normal -0.24 -0.76 0.61
outer loop
vertex 15 76 8
vertex 20 76 10
vertex 20 80 15
endloop
endfacet
facet normal -0.24 -0.76 0.61
outer loop
vertex 15 76 8
vertex 20 80 15
vertex 15 80 13
endloop
endfacet
facet normal -0.09 -0.89 0.45
outer loop
vertex 20 76 10
vertex 25 76 11
vertex 25 80 19
endloop
endfacet
facet normal -0.45 -0.70 0.56
outer loop
vertex 20 76 10
vertex 25 80 19
vertex 20 80 15
endloop
endfacet
facet normal -0.32 -0.79 0.53
outer loop
vertex 25 76 11
vertex 30 76 14
vertex 30 80 20
endloop
endfacet
facet normal -0.09 -0.89 0.45
outer loop
vertex 25 76 11
vertex 30 80 20
vertex 25 80 19
endloop
endfacet
facet normal -0.85 -0.24 0.47
outer loop
vertex 30 76 14
vertex 35 76 23
vertex 35 80 25
endloop
endfacet
facet normal -0.49 -0.73 0.49
outer loop
vertex 30 76 14
vertex 35 80 25
vertex 30 80 20
endloop
endfacet
facet normal -0.95 0.08 0.32
outer loop
vertex 35 76 23
vertex 40 76 38
vertex 40 80 37
endloop
endfacet
facet normal -0.91 -0.19 0.38
outer loop
vertex 35 76 23
vertex 40 80 37
vertex 35 80 25
endloop
endfacet
facet normal -0.19 -0.24 0.95
outer loop
vertex 40 76 38
vertex 45 76 39
vertex 45 80 40
endloop
endfacet
facet normal -0.50 0.21 0.84
outer loop
vertex 40 76 38
vertex 45 80 40
vertex 40 80 37
endloop
endfacet
facet normal 0.84 -0.45 0.30
outer loop
vertex 45 76 39
vertex 50 76 25
vertex 50 80 31
endloop
endfacet
facet normal 0.87 -0.12 0.48
outer loop
vertex 45 76 39
vertex 50 80 31
vertex 45 80 40
endloop
endfacet
facet normal 0.54 -0.77 0.34
outer loop
vertex 50 76 25
vertex 55 76 17
vertex 55 80 26
endloop
endfacet
facet normal 0.49 -0.73 0.49
outer loop
vertex 50 76 25
vertex 55 80 26
vertex 50 80 31
endloop
endfacet
facet normal 0.22 -0.81 0.54
outer loop
vertex 55 76 17
vertex 60 76 15
vertex 60 80 21
endloop
endfacet
facet normal 0.38 -0.85 0.38
outer loop
vertex 55 76 17
vertex 60 80 21
vertex 55 80 26
endloop
endfacet
facet normal 0.14 -0.70 0.70
outer loop
vertex 60 76 15
vertex 65 76 14
vertex 65 80 18
endloop
endfacet
facet normal 0.32 -0.79 0.53
outer loop
vertex 60 76 15
vertex 65 80 18
vertex 60 80 21
endloop
endfacet
facet normal -0.37 0.00 0.93
outer loop
vertex 65 76 14
vertex 70 76 16
vertex 70 80 16
endloop
endfacet
facet normal 0.27 -0.68 0.68
outer loop
vertex 65 76 14
vertex 70 80 16
vertex 65 80 18
endloop
endfacet
facet normal 0.00 0.24 0.97
outer loop
vertex 70 76 16
vertex 75 76 16
vertex 75 80 15
endloop
endfacet
facet normal 0.20 0.00 0.98
outer loop
vertex 70 76 16
vertex 75 80 15
vertex 70 80 16
endloop
endfacet
facet normal 0.18 -0.44 0.88
outer loop
vertex 75 76 16
vertex 80 76 15
vertex 80 80 17
endloop
endfacet
facet normal -0.36 0.23 0.90
outer loop
vertex 75 76 16
vertex 80 80 17
vertex 75 80 15
endloop
endfacet
facet normal 0.50 -0.21 0.84
outer loop
vertex 80 76 15
vertex 85 76 12
vertex 85 80 13
endloop
endfacet
facet normal 0.58 -0.36 0.73
outer loop
vertex 80 76 15
vertex 85 80 13
vertex 80 80 17
endloop
endfacet
facet normal 0.34 -0.42 0.84
outer loop
vertex 85 76 12
vertex 90 76 10
vertex 90 80 12
endloop
endfacet
facet normal 0.19 -0.24 0.95
outer loop
vertex 85 76 12
vertex 90 80 12
vertex 85 80 13
endloop
endfacet
facet normal 0.12 -0.77 0.62
outer loop
vertex 90 76 10
vertex 95 76 9
vertex 95 80 14
endloop
endfacet
facet normal -0.34 -0.42 0.84
outer loop
vertex 90 76 10
vertex 95 80 14
vertex 90 80 12
endloop
endfacet
facet normal -0.12 -0.77 0.62
outer loop
vertex 95 76 9
vertex 100 76 10
vertex 100 80 15
endloop
endfacet
facet normal -0.12 -0.77 0.62
outer loop
vertex 95 76 9
vertex 100 80 15
vertex 95 80 14
endloop
endfacet
facet normal 0.47 -0.39 0.79
outer loop
vertex 100 76 10
vertex 105 76 7
vertex 105 80 9
endloop
endfacet
facet normal 0.60 -0.62 0.50
outer loop
vertex 100 76 10
vertex 105 80 9
vertex 100 80 15
endloop
endfacet
facet normal 0.00 -0.71 0.71
outer loop
vertex 105 76 7
vertex 110 76 7
vertex 110 80 11
endloop
endfacet
facet normal -0.34 -0.42 0.84
outer loop
vertex 105 76 7
vertex 110 80 11
vertex 105 80 9
endloop
endfacet
facet normal -0.16 0.59 0.79
outer loop
vertex 0 80 9
vertex 5 80 10
vertex 5 84 7
endloop
endfacet
facet normal 0.00 0.45 0.89
outer loop
vertex 0 80 9
vertex 5 84 7
vertex 0 84 7
endloop
endfacet
facet normal -0.24 0.76 0.61
outer loop
vertex 5 80 10
vertex 10 80 12
vertex 10 84 7
endloop
endfacet
facet normal 0.00 0.60 0.80
outer loop
vertex 5 80 10
vertex 10 84 7
vertex 5 84 7
endloop
endfacet
facet normal -0.11 0.83 0.55
outer loop
vertex 10 80 12
vertex 15 80 13
vertex 15 84 7
endloop
endfacet
facet normal 0.00 0.78 0.62
outer loop
vertex 10 80 12
vertex 15 84 7
vertex 10 84 7
endloop
endfacet
facet normal -0.22 0.81 0.54
outer loop
vertex 15 80 13
vertex 20 80 15
vertex 20 84 9
endloop
endfacet
facet normal -0.22 0.81 0.54
outer loop
vertex 15 80 13
vertex 20 84 9
vertex 15 84 7
endloop
endfacet
facet normal -0.34 0.84 0.42
outer loop
vertex 20 80 15
vertex 25 80 19
vertex 25 84 11
endloop
endfacet
facet normal -0.22 0.81 0.54
outer loop
vertex 20 80 15
vertex 25 84 11
vertex 20 84 9
endloop
endfacet
facet normal -0.12 0.77 0.62
outer loop
vertex 25 80 19
vertex 30 80 20
vertex 30 84 15
endloop
endfacet
facet normal -0.34 0.84 0.42
outer loop
vertex 25 80 19
vertex 30 84 15
vertex 25 84 11
endloop
endfacet
facet normal -0.67 0.33 0.67
outer loop
vertex 30 80 20
vertex 35 80 25
vertex 35 84 23
endloop
endfacet
facet normal -0.71 0.55 0.44
outer loop
vertex 30 80 20
vertex 35 84 23
vertex 30 84 15
endloop
endfacet
facet normal -0.86 0.36 0.36
outer loop
vertex 35 80 25
vertex 40 80 37
vertex 40 84 33
endloop
endfacet
facet normal -0.87 0.22 0.44
outer loop
vertex 35 80 25
vertex 40 84 33
vertex 35 84 23
endloop
endfacet
facet normal -0.51 0.00 0.86
outer loop
vertex 40 80 37
vertex 45 80 40
vertex 45 84 40
endloop
endfacet
facet normal -0.70 0.50 0.50
outer loop
vertex 40 80 37
vertex 45 84 40
vertex 40 84 33
endloop
endfacet
facet normal 0.87 0.12 0.48
outer loop
vertex 45 80 40
vertex 50 80 31
vertex 50 84 30
endloop
endfacet
facet normal 0.89 0.00 0.45
outer loop
vertex 45 80 40
vertex 50 84 30
vertex 45 84 40
endloop
endfacet
facet normal 0.44 0.78 0.44
outer loop
vertex 50 80 31
vertex 55 80 26
vertex 55 84 19
endloop
endfacet
facet normal 0.91 0.10 0.41
outer loop
vertex 50 80 31
vertex 55 84 19
vertex 50 84 30
endloop
endfacet
facet normal 0.41 0.82 0.41
outer loop
vertex 55 80 26
vertex 60 80 21
vertex 60 84 13
endloop
endfacet
facet normal 0.51 0.75 0.43
outer loop
vertex 55 80 26
vertex 60 84 13
vertex 55 84 19
endloop
endfacet
facet normal 0.32 0.79 0.53
outer loop
vertex 60 80 21
vertex 65 80 18
vertex 65 84 12
endloop
endfacet
facet normal 0.09 0.89 0.45
outer loop
vertex 60 80 21
vertex 65 84 12
vertex 60 84 13
endloop
endfacet
facet normal 0.22 0.81 0.54
outer loop
vertex 65 80 18
vertex 70 80 16
vertex 70 84 10
endloop
endfacet
facet normal 0.22 0.81 0.54
outer loop
vertex 65 80 18
vertex 70 84 10
vertex 65 84 12
endloop
endfacet
facet normal 0.11 0.83 0.55
outer loop
vertex 70 80 16
vertex 75 80 15
vertex 75 84 9
endloop
endfacet
facet normal 0.11 0.83 0.55
outer loop
vertex 70 80 16
vertex 75 84 9
vertex 70 84 10
endloop
endfacet
facet normal -0.18 0.88 0.44
outer loop
vertex 75 80 15
vertex 80 80 17
vertex 80 84 9
endloop
endfacet
facet normal 0.00 0.83 0.55
outer loop
vertex 75 80 15
vertex 80 84 9
vertex 75 84 9
endloop
endfacet
facet normal 0.49 0.62 0.62
outer loop
vertex 80 80 17
vertex 85 80 13
vertex 85 84 9
endloop
endfacet
facet normal 0.00 0.89 0.45
outer loop
vertex 80 80 17
vertex 85 84 9
vertex 80 84 9
endloop
endfacet
facet normal 0.16 0.59 0.79
outer loop
vertex 85 80 13
vertex 90 80 12
vertex 90 84 9
endloop
endfacet
facet normal 0.00 0.71 0.71
outer loop
vertex 85 80 13
vertex 90 84 9
vertex 85 84 9
endloop
endfacet
facet normal -0.22 0.81 0.54
outer loop
vertex 90 80 12
vertex 95 80 14
vertex 95 84 8
endloop
endfacet
facet normal 0.16 0.59 0.79
outer loop
vertex 90 80 12
vertex 95 84 8
vertex 90 84 9
endloop
endfacet
facet normal -0.10 0.86 0.49
outer loop
vertex 95 80 14
vertex 100 80 15
vertex 100 84 8
endloop
endfacet
facet normal 0.00 0.83 0.55
outer loop
vertex 95 80 14
vertex 100 84 8
vertex 95 84 8
endloop
endfacet
facet normal 0.73 0.30 0.61
outer loop
vertex 100 80 15
vertex 105 80 9
vertex 105 84 7
endloop
endfacet
facet normal 0.10 0.86 0.49
outer loop
vertex 100 80 15
vertex 105 84 7
vertex 100 84 8
endloop
endfacet
facet normal -0.27 0.68 0.68
outer loop
vertex 105 80 9
vertex 110 80 11
vertex 110 84 7
endloop
endfacet
facet normal 0.00 0.45 0.89
outer loop
vertex 105 80 9
vertex 110 84 7
vertex 105 84 7
endloop
endfacet
facet normal 0.00 0.00 1.00
outer loop
vertex 0 84 7
vertex 5 84 7
vertex 5 88 7
endloop
endfacet
facet normal 0.00 0.00 1.00
outer loop
vertex 0 84 7
vertex 5 88 7
vertex 0 88 7
endloop
endfacet
facet normal 0.00 -0.24 0.97
outer loop
vertex 5 84 7
vertex 10 84 7
vertex 10 88 8
endloop
endfacet
facet normal -0.20 0.00 0.98
outer loop
vertex 5 84 7
vertex 10 88 8
vertex 5 88 7
endloop
endfacet
facet normal 0.00 -0.45 0.89
outer loop
vertex 10 84 7
vertex 15 84 7
vertex 15 88 9
endloop
endfacet
facet normal -0.19 -0.24 0.95
outer loop
vertex 10 84 7
vertex 15 88 9
vertex 10 88 8
endloop
endfacet
facet normal -0.36 -0.23 0.90
outer loop
vertex 15 84 7
vertex 20 84 9
vertex 20 88 10
endloop
endfacet
facet normal -0.18 -0.44 0.88
outer loop
vertex 15 84 7
vertex 20 88 10
vertex 15 88 9
endloop
endfacet
facet normal -0.34 -0.42 0.84
outer loop
vertex 20 84 9
vertex 25 84 11
vertex 25 88 13
endloop
endfacet
facet normal -0.50 -0.21 0.84
outer loop
vertex 20 84 9
vertex 25 88 13
vertex 20 88 10
endloop
endfacet
facet normal -0.62 0.00 0.78
outer loop
vertex 25 84 11
vertex 30 84 15
vertex 30 88 15
endloop
endfacet
facet normal -0.34 -0.42 0.84
outer loop
vertex 25 84 11
vertex 30 88 15
vertex 25 88 13
endloop
endfacet
facet normal -0.82 -0.26 0.51
outer loop
vertex 30 84 15
vertex 35 84 23
vertex 35 88 25
endloop
endfacet
facet normal -0.89 0.00 0.45
outer loop
vertex 30 84 15
vertex 35 88 25
vertex 30 88 15
endloop
endfacet
facet normal -0.70 -0.62 0.35
outer loop
vertex 35 84 23
vertex 40 84 33
vertex 40 88 40
endloop
endfacet
facet normal -0.94 -0.16 0.31
outer loop
vertex 35 84 23
vertex 40 88 40
vertex 35 88 25
endloop
endfacet
facet normal -0.81 0.14 0.58
outer loop
vertex 40 84 33
vertex 45 84 40
vertex 45 88 39
endloop
endfacet
facet normal 0.10 -0.86 0.49
outer loop
vertex 40 84 33
vertex 45 88 39
vertex 40 88 40
endloop
endfacet
facet normal 0.78 0.49 0.39
outer loop
vertex 45 84 40
vertex 50 84 30
vertex 50 88 25
endloop
endfacet
facet normal 0.94 0.08 0.34
outer loop
vertex 45 84 40
vertex 50 88 25
vertex 45 88 39
endloop
endfacet
facet normal 0.87 0.30 0.40
outer loop
vertex 50 84 30
vertex 55 84 19
vertex 55 88 16
endloop
endfacet
facet normal 0.75 0.52 0.42
outer loop
vertex 50 84 30
vertex 55 88 16
vertex 50 88 25
endloop
endfacet
facet normal 0.77 0.00 0.64
outer loop
vertex 55 84 19
vertex 60 84 13
vertex 60 88 13
endloop
endfacet
facet normal 0.43 0.54 0.72
outer loop
vertex 55 84 19
vertex 60 88 13
vertex 55 88 16
endloop
endfacet
facet normal 0.20 0.00 0.98
outer loop
vertex 60 84 13
vertex 65 84 12
vertex 65 88 12
endloop
endfacet
facet normal 0.20 0.00 0.98
outer loop
vertex 60 84 13
vertex 65 88 12
vertex 60 88 13
endloop
endfacet
facet normal 0.36 -0.23 0.90
outer loop
vertex 65 84 12
vertex 70 84 10
vertex 70 88 11
endloop
endfacet
facet normal 0.20 0.00 0.98
outer loop
vertex 65 84 12
vertex 70 88 11
vertex 65 88 12
endloop
endfacet
facet normal 0.19 -0.24 0.95
outer loop
vertex 70 84 10
vertex 75 84 9
vertex 75 88 10
endloop
endfacet
facet normal 0.19 -0.24 0.95
outer loop
vertex 70 84 10
vertex 75 88 10
vertex 70 88 11
endloop
endfacet
facet normal 0.00 -0.24 0.97
outer loop
vertex 75 84 9
vertex 80 84 9
vertex 80 88 10
endloop
endfacet
facet normal 0.00 -0.24 0.97
outer loop
vertex 75 84 9
vertex 80 88 10
vertex 75 88 10
endloop
endfacet
facet normal 0.00 -0.24 0.97
outer loop
vertex 80 84 9
vertex 85 84 9
vertex 85 88 10
endloop
endfacet
facet normal 0.00 -0.24 0.97
outer loop
vertex 80 84 9
vertex 85 88 10
vertex 80 88 10
endloop
endfacet
facet normal 0.00 0.00 1.00
outer loop
vertex 85 84 9
vertex 90 84 9
vertex 90 88 9
endloop
endfacet
facet normal 0.19 -0.24 0.95
outer loop
vertex 85 84 9
vertex 90 88 9
vertex 85 88 10
endloop
endfacet
facet normal 0.19 -0.24 0.95
outer loop
vertex 90 84 9
vertex 95 84 8
vertex 95 88 9
endloop
endfacet
facet normal 0.00 0.00 1.00
outer loop
vertex 90 84 9
vertex 95 88 9
vertex 90 88 9
endloop
endfacet
facet normal 0.00 -0.24 0.97
outer loop
vertex 95 84 8
vertex 100 84 8
vertex 100 88 9
endloop
endfacet
facet normal 0.00 -0.24 0.97
outer loop
vertex 95 84 8
vertex 100 88 9
vertex 95 88 9
endloop
endfacet
facet normal 0.20 0.00 0.98
outer loop
vertex 100 84 8
vertex 105 84 7
vertex 105 88 7
endloop
endfacet
facet normal 0.36 -0.23 0.90
outer loop
vertex 100 84 8
vertex 105 88 7
vertex 100 88 9
endloop
endfacet
facet normal 0.00 0.00 1.00
outer loop
vertex 105 84 7
vertex 110 84 7
vertex 110 88 7
endloop
endfacet
facet normal 0.00 0.00 1.00
outer loop
vertex 105 84 7
vertex 110 88 7
vertex 105 88 7
endloop
endfacet
facet normal 0.00 0.00 1.00
outer loop
vertex 0 88 7
vertex 5 88 7
vertex 5 92 7
endloop
endfacet
facet normal 0.19 -0.24 0.95
outer loop
vertex 0 88 7
vertex 5 92 7
vertex 0 92 8
endloop
endfacet
facet normal -0.19 -0.24 0.95
outer loop
vertex 5 88 7
vertex 10 88 8
vertex 10 92 9
endloop
endfacet
facet normal -0.37 0.00 0.93
outer loop
vertex 5 88 7
vertex 10 92 9
vertex 5 92 7
endloop
endfacet
facet normal -0.14 -0.70 0.70
outer loop
vertex 10 88 8
vertex 15 88 9
vertex 15 92 13
endloop
endfacet
facet normal -0.61 -0.19 0.77
outer loop
vertex 10 88 8
vertex 15 92 13
vertex 10 92 9
endloop
endfacet
facet normal -0.18 -0.44 0.88
outer loop
vertex 15 88 9
vertex 20 88 10
vertex 20 92 12
endloop
endfacet
facet normal 0.14 -0.70 0.70
outer loop
vertex 15 88 9
vertex 20 92 12
vertex 15 92 13
endloop
endfacet
facet normal -0.50 -0.21 0.84
outer loop
vertex 20 88 10
vertex 25 88 13
vertex 25 92 14
endloop
endfacet
facet normal -0.34 -0.42 0.84
outer loop
vertex 20 88 10
vertex 25 92 14
vertex 20 92 12
endloop
endfacet
facet normal -0.19 -0.85 0.49
outer loop
vertex 25 88 13
vertex 30 88 15
vertex 30 92 22
endloop
endfacet
facet normal -0.84 -0.13 0.53
outer loop
vertex 25 88 13
vertex 30 92 22
vertex 25 92 14
endloop
endfacet
facet normal -0.87 -0.22 0.44
outer loop
vertex 30 88 15
vertex 35 88 25
vertex 35 92 27
endloop
endfacet
facet normal -0.44 -0.78 0.44
outer loop
vertex 30 88 15
vertex 35 92 27
vertex 30 92 22
endloop
endfacet
facet normal -0.77 0.58 0.26
outer loop
vertex 35 88 25
vertex 40 88 40
vertex 40 92 31
endloop
endfacet
facet normal -0.58 -0.36 0.73
outer loop
vertex 35 88 25
vertex 40 92 31
vertex 35 92 27
endloop
endfacet
facet normal 0.19 -0.24 0.95
outer loop
vertex 40 88 40
vertex 45 88 39
vertex 45 92 40
endloop
endfacet
facet normal -0.59 0.74 0.33
outer loop
vertex 40 88 40
vertex 45 92 40
vertex 40 92 31
endloop
endfacet
facet normal 0.91 -0.24 0.33
outer loop
vertex 45 88 39
vertex 50 88 25
vertex 50 92 28
endloop
endfacet
facet normal 0.92 -0.10 0.38
outer loop
vertex 45 88 39
vertex 50 92 28
vertex 45 92 40
endloop
endfacet
facet normal 0.82 -0.34 0.46
outer loop
vertex 50 88 25
vertex 55 88 16
vertex 55 92 19
endloop
endfacet
facet normal 0.82 -0.34 0.46
outer loop
vertex 50 88 25
vertex 55 92 19
vertex 50 92 28
endloop
endfacet
facet normal 0.39 -0.65 0.65
outer loop
vertex 55 88 16
vertex 60 88 13
vertex 60 92 17
endloop
endfacet
facet normal 0.30 -0.57 0.76
outer loop
vertex 55 88 16
vertex 60 92 17
vertex 55 92 19
endloop
endfacet
facet normal 0.20 0.00 0.98
outer loop
vertex 60 88 13
vertex 65 88 12
vertex 65 92 12
endloop
endfacet
facet normal 0.58 -0.58 0.58
outer loop
vertex 60 88 13
vertex 65 92 12
vertex 60 92 17
endloop
endfacet
facet normal 0.19 -0.24 0.95
outer loop
vertex 65 88 12
vertex 70 88 11
vertex 70 92 12
endloop
endfacet
facet normal 0.00 0.00 1.00
outer loop
vertex 65 88 12
vertex 70 92 12
vertex 65 92 12
endloop
endfacet
facet normal 0.20 0.00 0.98
outer loop
vertex 70 88 11
vertex 75 88 10
vertex 75 92 10
endloop
endfacet
facet normal 0.36 -0.23 0.90
outer loop
vertex 70 88 11
vertex 75 92 10
vertex 70 92 12
endloop
endfacet
facet normal 0.00 0.00 1.00
outer loop
vertex 75 88 10
vertex 80 88 10
vertex 80 92 10
endloop
endfacet
facet normal 0.00 0.00 1.00
outer loop
vertex 75 88 10
vertex 80 92 10
vertex 75 92 10
endloop
endfacet
facet normal 0.00 0.24 0.97
outer loop
vertex 80 88 10
vertex 85 88 10
vertex 85 92 9
endloop
endfacet
facet normal 0.20 0.00 0.98
outer loop
vertex 80 88 10
vertex 85 92 9
vertex 80 92 10
endloop
endfacet
facet normal 0.19 -0.24 0.95
outer loop
vertex 85 88 10
vertex 90 88 9
vertex 90 92 10
endloop
endfacet
facet normal -0.19 0.24 0.95
outer loop
vertex 85 88 10
vertex 90 92 10
vertex 85 92 9
endloop
endfacet
facet normal 0.00 -0.24 0.97
outer loop
vertex 90 88 9
vertex 95 88 9
vertex 95 92 10
endloop
endfacet
facet normal 0.00 -0.24 0.97
outer loop
vertex 90 88 9
vertex 95 92 10
vertex 90 92 10
endloop
endfacet
facet normal 0.00 -0.24 0.97
outer loop
vertex 95 88 9
vertex 100 88 9
vertex 100 92 10
endloop
endfacet
facet normal 0.00 -0.24 0.97
outer loop
vertex 95 88 9
vertex 100 92 10
vertex 95 92 10
endloop
endfacet
facet normal 0.37 0.00 0.93
outer loop
vertex 100 88 9
vertex 105 88 7
vertex 105 92 7
endloop
endfacet
facet normal 0.50 -0.21 0.84
outer loop
vertex 100 88 9
vertex 105 92 7
vertex 100 92 10
endloop
endfacet
facet normal 0.00 0.00 1.00
outer loop
vertex 105 88 7
vertex 110 88 7
vertex 110 92 7
endloop
endfacet
facet normal 0.00 0.00 1.00
outer loop
vertex 105 88 7
vertex 110 92 7
vertex 105 92 7
endloop
endfacet
facet normal 0.20 0.00 0.98
outer loop
vertex 0 92 8
vertex 5 92 7
vertex 5 96 7
endloop
endfacet
facet normal -0.18 0.44 0.88
outer loop
vertex 0 92 8
vertex 5 96 7
vertex 0 96 6
endloop
endfacet
facet normal -0.34 0.42 0.84
outer loop
vertex 5 92 7
vertex 10 92 9
vertex 10 96 7
endloop
endfacet
facet normal 0.00 0.00 1.00
outer loop
vertex 5 92 7
vertex 10 96 7
vertex 5 96 7
endloop
endfacet
facet normal -0.45 0.70 0.56
outer loop
vertex 10 92 9
vertex 15 92 13
vertex 15 96 8
endloop
endfacet
facet normal -0.18 0.44 0.88
outer loop
vertex 10 92 9
vertex 15 96 8
vertex 10 96 7
endloop
endfacet
facet normal 0.18 0.44 0.88
outer loop
vertex 15 92 13
vertex 20 92 12
vertex 20 96 10
endloop
endfacet
facet normal -0.24 0.76 0.61
outer loop
vertex 15 92 13
vertex 20 96 10
vertex 15 96 8
endloop
endfacet
facet normal -0.34 0.42 0.84
outer loop
vertex 20 92 12
vertex 25 92 14
vertex 25 96 12
endloop
endfacet
facet normal -0.34 0.42 0.84
outer loop
vertex 20 92 12
vertex 25 96 12
vertex 20 96 10
endloop
endfacet
facet normal -0.62 0.68 0.39
outer loop
vertex 25 92 14
vertex 30 92 22
vertex 30 96 15
endloop
endfacet
facet normal -0.47 0.39 0.79
outer loop
vertex 25 92 14
vertex 30 96 15
vertex 25 96 12
endloop
endfacet
facet normal -0.62 0.47 0.62
outer loop
vertex 30 92 22
vertex 35 92 27
vertex 35 96 24
endloop
endfacet
facet normal -0.67 0.65 0.37
outer loop
vertex 30 92 22
vertex 35 96 24
vertex 30 96 15
endloop
endfacet
facet normal -0.54 -0.51 0.67
outer loop
vertex 35 92 27
vertex 40 92 31
vertex 40 96 34
endloop
endfacet
facet normal -0.85 0.32 0.42
outer loop
vertex 35 92 27
vertex 40 96 34
vertex 35 96 24
endloop
endfacet
facet normal -0.87 0.00 0.49
outer loop
vertex 40 92 31
vertex 45 92 40
vertex 45 96 40
endloop
endfacet
facet normal -0.69 -0.43 0.58
outer loop
vertex 40 92 31
vertex 45 96 40
vertex 40 96 34
endloop
endfacet
facet normal 0.92 -0.10 0.38
outer loop
vertex 45 92 40
vertex 50 92 28
vertex 50 96 29
endloop
endfacet
facet normal 0.91 0.00 0.41
outer loop
vertex 45 92 40
vertex 50 96 29
vertex 45 96 40
endloop
endfacet
facet normal 0.85 0.24 0.47
outer loop
vertex 50 92 28
vertex 55 92 19
vertex 55 96 17
endloop
endfacet
facet normal 0.92 -0.10 0.38
outer loop
vertex 50 92 28
vertex 55 96 17
vertex 50 96 29
endloop
endfacet
facet normal 0.24 0.76 0.61
outer loop
vertex 55 92 19
vertex 60 92 17
vertex 60 96 12
endloop
endfacet
facet normal 0.67 0.33 0.67
outer loop
vertex 55 92 19
vertex 60 96 12
vertex 55 96 17
endloop
endfacet
facet normal 0.67 0.33 0.67
outer loop
vertex 60 92 17
vertex 65 92 12
vertex 65 96 10
endloop
endfacet
facet normal 0.24 0.76 0.61
outer loop
vertex 60 92 17
vertex 65 96 10
vertex 60 96 12
endloop
endfacet
facet normal 0.00 0.60 0.80
outer loop
vertex 65 92 12
vertex 70 92 12
vertex 70 96 9
endloop
endfacet
facet normal 0.18 0.44 0.88
outer loop
vertex 65 92 12
vertex 70 96 9
vertex 65 96 10
endloop
endfacet
facet normal 0.34 0.42 0.84
outer loop
vertex 70 92 12
vertex 75 92 10
vertex 75 96 8
endloop
endfacet
facet normal 0.16 0.59 0.79
outer loop
vertex 70 92 12
vertex 75 96 8
vertex 70 96 9
endloop
endfacet
facet normal 0.00 0.45 0.89
outer loop
vertex 75 92 10
vertex 80 92 10
vertex 80 96 8
endloop
endfacet
facet normal 0.00 0.45 0.89
outer loop
vertex 75 92 10
vertex 80 96 8
vertex 75 96 8
endloop
endfacet
facet normal 0.19 0.24 0.95
outer loop
vertex 80 92 10
vertex 85 92 9
vertex 85 96 8
endloop
endfacet
facet normal 0.00 0.45 0.89
outer loop
vertex 80 92 10
vertex 85 96 8
vertex 80 96 8
endloop
endfacet
facet normal -0.18 0.44 0.88
outer loop
vertex 85 92 9
vertex 90 92 10
vertex 90 96 8
endloop
endfacet
facet normal 0.00 0.24 0.97
outer loop
vertex 85 92 9
vertex 90 96 8
vertex 85 96 8
endloop
endfacet
facet normal 0.00 0.45 0.89
outer loop
vertex 90 92 10
vertex 95 92 10
vertex 95 96 8
endloop
endfacet
facet normal 0.00 0.45 0.89
outer loop
vertex 90 92 10
vertex 95 96 8
vertex 90 96 8
endloop
endfacet
facet normal 0.00 0.45 0.89
outer loop
vertex 95 92 10
vertex 100 92 10
vertex 100 96 8
endloop
endfacet
facet normal 0.00 0.45 0.89
outer loop
vertex 95 92 10
vertex 100 96 8
vertex 95 96 8
endloop
endfacet
facet normal 0.51 0.00 0.86
outer loop
vertex 100 92 10
vertex 105 92 7
vertex 105 96 7
endloop
endfacet
facet normal 0.18 0.44 0.88
outer loop
vertex 100 92 10
vertex 105 96 7
vertex 100 96 8
endloop
endfacet
facet normal 0.00 0.00 1.00
outer loop
vertex 105 92 7
vertex 110 92 7
vertex 110 96 7
endloop
endfacet
facet normal 0.00 0.00 1.00
outer loop
vertex 105 92 7
vertex 110 96 7
vertex 105 96 7
endloop
endfacet
facet normal -0.19 0.24 0.95
outer loop
vertex 0 96 6
vertex 5 96 7
vertex 5 100 6
endloop
endfacet
facet normal 0.00 0.00 1.00
outer loop
vertex 0 96 6
vertex 5 100 6
vertex 0 100 6
endloop
endfacet
facet normal 0.00 -0.24 0.97
outer loop
vertex 5 96 7
vertex 10 96 7
vertex 10 100 8
endloop
endfacet
facet normal -0.36 0.23 0.90
outer loop
vertex 5 96 7
vertex 10 100 8
vertex 5 100 6
endloop
endfacet
facet normal -0.18 -0.44 0.88
outer loop
vertex 10 96 7
vertex 15 96 8
vertex 15 100 10
endloop
endfacet
facet normal -0.36 -0.23 0.90
outer loop
vertex 10 96 7
vertex 15 100 10
vertex 10 100 8
endloop
endfacet
facet normal -0.36 -0.23 0.90
outer loop
vertex 15 96 8
vertex 20 96 10
vertex 20 100 11
endloop
endfacet
facet normal -0.18 -0.44 0.88
outer loop
vertex 15 96 8
vertex 20 100 11
vertex 15 100 10
endloop
endfacet
facet normal -0.30 -0.57 0.76
outer loop
vertex 20 96 10
vertex 25 96 12
vertex 25 100 15
endloop
endfacet
facet normal -0.61 -0.19 0.77
outer loop
vertex 20 96 10
vertex 25 100 15
vertex 20 100 11
endloop
endfacet
facet normal -0.35 -0.73 0.58
outer loop
vertex 25 96 12
vertex 30 96 15
vertex 30 100 20
endloop
endfacet
facet normal -0.62 -0.47 0.62
outer loop
vertex 25 96 12
vertex 30 100 20
vertex 25 100 15
endloop
endfacet
facet normal -0.82 -0.34 0.46
outer loop
vertex 30 96 15
vertex 35 96 24
vertex 35 100 27
endloop
endfacet
facet normal -0.66 -0.59 0.47
outer loop
vertex 30 96 15
vertex 35 100 27
vertex 30 100 20
endloop
endfacet
facet normal -0.78 -0.49 0.39
outer loop
vertex 35 96 24
vertex 40 96 34
vertex 40 100 39
endloop
endfacet
facet normal -0.89 -0.28 0.37
outer loop
vertex 35 96 24
vertex 40 100 39
vertex 35 100 27
endloop
endfacet
facet normal -0.77 0.00 0.64
outer loop
vertex 40 96 34
vertex 45 96 40
vertex 45 100 40
endloop
endfacet
facet normal -0.12 -0.77 0.62
outer loop
vertex 40 96 34
vertex 45 100 40
vertex 40 100 39
endloop
endfacet
facet normal 0.91 -0.10 0.41
outer loop
vertex 45 96 40
vertex 50 96 29
vertex 50 100 30
endloop
endfacet
facet normal 0.89 0.00 0.45
outer loop
vertex 45 96 40
vertex 50 100 30
vertex 45 100 40
endloop
endfacet
facet normal 0.91 -0.19 0.38
outer loop
vertex 50 96 29
vertex 55 96 17
vertex 55 100 19
endloop
endfacet
facet normal 0.91 -0.10 0.41
outer loop
vertex 50 96 29
vertex 55 100 19
vertex 50 100 30
endloop
endfacet
facet normal 0.67 -0.33 0.67
outer loop
vertex 55 96 17
vertex 60 96 12
vertex 60 100 14
endloop
endfacet
facet normal 0.67 -0.33 0.67
outer loop
vertex 55 96 17
vertex 60 100 14
vertex 55 100 19
endloop
endfacet
facet normal 0.37 0.00 0.93
outer loop
vertex 60 96 12
vertex 65 96 10
vertex 65 100 10
endloop
endfacet
facet normal 0.58 -0.36 0.73
outer loop
vertex 60 96 12
vertex 65 100 10
vertex 60 100 14
endloop
endfacet
facet normal 0.20 0.00 0.98
outer loop
vertex 65 96 10
vertex 70 96 9
vertex 70 100 9
endloop
endfacet
facet normal 0.20 0.00 0.98
outer loop
vertex 65 96 10
vertex 70 100 9
vertex 65 100 10
endloop
endfacet
facet normal 0.19 -0.24 0.95
outer loop
vertex 70 96 9
vertex 75 96 8
vertex 75 100 9
endloop
endfacet
facet normal 0.00 0.00 1.00
outer loop
vertex 70 96 9
vertex 75 100 9
vertex 70 100 9
endloop
endfacet
facet normal 0.00 -0.24 0.97
outer loop
vertex 75 96 8
vertex 80 96 8
vertex 80 100 9
endloop
endfacet
facet normal 0.00 -0.24 0.97
outer loop
vertex 75 96 8
vertex 80 100 9
vertex 75 100 9
endloop
endfacet
facet normal 0.00 0.00 1.00
outer loop
vertex 80 96 8
vertex 85 96 8
vertex 85 100 8
endloop
endfacet
facet normal 0.19 -0.24 0.95
outer loop
vertex 80 96 8
vertex 85 100 8
vertex 80 100 9
endloop
endfacet
facet normal 0.00 -0.24 0.97
outer loop
vertex 85 96 8
vertex 90 96 8
vertex 90 100 9
endloop
endfacet
facet normal -0.20 0.00 0.98
outer loop
vertex 85 96 8
vertex 90 100 9
vertex 85 100 8
endloop
endfacet
facet normal 0.00 0.00 1.00
outer loop
vertex 90 96 8
vertex 95 96 8
vertex 95 100 8
endloop
endfacet
facet normal 0.19 -0.24 0.95
outer loop
vertex 90 96 8
vertex 95 100 8
vertex 90 100 9
endloop
endfacet
facet normal 0.00 0.24 0.97
outer loop
vertex 95 96 8
vertex 100 96 8
vertex 100 100 7
endloop
endfacet
facet normal 0.20 0.00 0.98
outer loop
vertex 95 96 8
vertex 100 100 7
vertex 95 100 8
endloop
endfacet
facet normal 0.20 0.00 0.98
outer loop
vertex 100 96 8
vertex 105 96 7
vertex 105 100 7
endloop
endfacet
facet normal 0.00 0.24 0.97
outer loop
vertex 100 96 8
vertex 105 100 7
vertex 100 100 7
endloop
endfacet
facet normal 0.00 0.00 1.00
outer loop
vertex 105 96 7
vertex 110 96 7
vertex 110 100 7
endloop
endfacet
facet normal 0.00 0.00 1.00
outer loop
vertex 105 96 7
vertex 110 100 7
vertex 105 100 7
endloop
endfacet
facet normal 0.00 -1.00 0.00
outer loop
vertex 0 0 0
vertex 5 0 0
vertex 5 0 7
endloop
endfacet
facet normal 0.00 -1.00 0.00
outer loop
vertex 0 0 0
vertex 5 0 7
vertex 0 0 7
endloop
endfacet
facet normal 0.00 1.00 0.00
outer loop
vertex 5 100 0
vertex 0 100 0
vertex 0 100 6
endloop
endfacet
facet normal 0.00 1.00 0.00
outer loop
vertex 5 100 0
vertex 0 100 6
vertex 5 100 6
endloop
endfacet
facet normal 0.00 -1.00 0.00
outer loop
vertex 5 0 0
vertex 10 0 0
vertex 10 0 7
endloop
endfacet
facet normal 0.00 -1.00 0.00
outer loop
vertex 5 0 0
vertex 10 0 7
vertex 5 0 7
endloop
endfacet
facet normal 0.00 1.00 0.00
outer loop
vertex 10 100 0
vertex 5 100 0
vertex 5 100 6
endloop
endfacet
facet normal 0.00 1.00 0.00
outer loop
vertex 10 100 0
vertex 5 100 6
vertex 10 100 8
endloop
endfacet
facet normal 0.00 -1.00 0.00
outer loop
vertex 10 0 0
vertex 15 0 0
vertex 15 0 9
endloop
endfacet
facet normal 0.00 -1.00 0.00
outer loop
vertex 10 0 0
vertex 15 0 9
vertex 10 0 7
endloop
endfacet
facet normal 0.00 1.00 0.00
outer loop
vertex 15 100 0
vertex 10 100 0
vertex 10 100 8
endloop
endfacet
facet normal 0.00 1.00 0.00
outer loop
vertex 15 100 0
vertex 10 100 8
vertex 15 100 10
endloop
endfacet
facet normal 0.00 -1.00 0.00
outer loop
vertex 15 0 0
vertex 20 0 0
vertex 20 0 9
endloop
endfacet
facet normal 0.00 -1.00 0.00
outer loop
vertex 15 0 0
vertex 20 0 9
vertex 15 0 9
endloop
endfacet
facet normal 0.00 1.00 0.00
outer loop
vertex 20 100 0
vertex 15 100 0
vertex 15 100 10
endloop
endfacet
facet normal 0.00 1.00 0.00
outer loop
vertex 20 100 0
vertex 15 100 10
vertex 20 100 11
endloop
endfacet
facet normal 0.00 -1.00 0.00
outer loop
vertex 20 0 0
vertex 25 0 0
vertex 25 0 9
endloop
endfacet
facet normal 0.00 -1.00 0.00
outer loop
vertex 20 0 0
vertex 25 0 9
vertex 20 0 9
endloop
endfacet
facet normal 0.00 1.00 0.00
outer loop
vertex 25 100 0
vertex 20 100 0
vertex 20 100 11
endloop
endfacet
facet normal 0.00 1.00 0.00
outer loop
vertex 25 100 0
vertex 20 100 11
vertex 25 100 15
endloop
endfacet
facet normal 0.00 -1.00 0.00
outer loop
vertex 25 0 0
vertex 30 0 0
vertex 30 0 10
endloop
endfacet
facet normal 0.00 -1.00 0.00
outer loop
vertex 25 0 0
vertex 30 0 10
vertex 25 0 9
endloop
endfacet
facet normal 0.00 1.00 0.00
outer loop
vertex 30 100 0
vertex 25 100 0
vertex 25 100 15
endloop
endfacet
facet normal 0.00 1.00 0.00
outer loop
vertex 30 100 0
vertex 25 100 15
vertex 30 100 20
endloop
endfacet
facet normal 0.00 -1.00 0.00
outer loop
vertex 30 0 0
vertex 35 0 0
vertex 35 0 13
endloop
endfacet
facet normal 0.00 -1.00 0.00
outer loop
vertex 30 0 0
vertex 35 0 13
vertex 30 0 10
endloop
endfacet
facet normal 0.00 1.00 0.00
outer loop
vertex 35 100 0
vertex 30 100 0
vertex 30 100 20
endloop
endfacet
facet normal 0.00 1.00 0.00
outer loop
vertex 35 100 0
vertex 30 100 20
vertex 35 100 27
endloop
endfacet
facet normal 0.00 -1.00 0.00
outer loop
vertex 35 0 0
vertex 40 0 0
vertex 40 0 23
endloop
endfacet
facet normal 0.00 -1.00 0.00
outer loop
vertex 35 0 0
vertex 40 0 23
vertex 35 0 13
endloop
endfacet
facet normal 0.00 1.00 0.00
outer loop
vertex 40 100 0
vertex 35 100 0
vertex 35 100 27
endloop
endfacet
facet normal 0.00 1.00 0.00
outer loop
vertex 40 100 0
vertex 35 100 27
vertex 40 100 39
endloop
endfacet
facet normal 0.00 -1.00 0.00
outer loop
vertex 40 0 0
vertex 45 0 0
vertex 45 0 27
endloop
endfacet
facet normal 0.00 -1.00 0.00
outer loop
vertex 40 0 0
vertex 45 0 27
vertex 40 0 23
endloop
endfacet
facet normal 0.00 1.00 0.00
outer loop
vertex 45 100 0
vertex 40 100 0
vertex 40 100 39
endloop
endfacet
facet normal 0.00 1.00 0.00
outer loop
vertex 45 100 0
vertex 40 100 39
vertex 45 100 40
endloop
endfacet
facet normal 0.00 -1.00 0.00
outer loop
vertex 45 0 0
vertex 50 0 0
vertex 50 0 20
endloop
endfacet
facet normal 0.00 -1.00 0.00
outer loop
vertex 45 0 0
vertex 50 0 20
vertex 45 0 27
endloop
endfacet
facet normal 0.00 1.00 0.00
outer loop
vertex 50 100 0
vertex 45 100 0
vertex 45 100 40
endloop
endfacet
facet normal 0.00 1.00 0.00
outer loop
vertex 50 100 0
vertex 45 100 40
vertex 50 100 30
endloop
endfacet
facet normal 0.00 -1.00 0.00
outer loop
vertex 50 0 0
vertex 55 0 0
vertex 55 0 18
endloop
endfacet
facet normal 0.00 -1.00 0.00
outer loop
vertex 50 0 0
vertex 55 0 18
vertex 50 0 20
endloop
endfacet
facet normal 0.00 1.00 0.00
outer loop
vertex 55 100 0
vertex 50 100 0
vertex 50 100 30
endloop
endfacet
facet normal 0.00 1.00 0.00
outer loop
vertex 55 100 0
vertex 50 100 30
vertex 55 100 19
endloop
endfacet
facet normal 0.00 -1.00 0.00
outer loop
vertex 55 0 0
vertex 60 0 0
vertex 60 0 21
endloop
endfacet
facet normal 0.00 -1.00 0.00
outer loop
vertex 55 0 0
vertex 60 0 21
vertex 55 0 18
endloop
endfacet
facet normal 0.00 1.00 0.00
outer loop
vertex 60 100 0
vertex 55 100 0
vertex 55 100 19
endloop
endfacet
facet normal 0.00 1.00 0.00
outer loop
vertex 60 100 0
vertex 55 100 19
vertex 60 100 14
endloop
endfacet
facet normal 0.00 -1.00 0.00
outer loop
vertex 60 0 0
vertex 65 0 0
vertex 65 0 30
endloop
endfacet
facet normal 0.00 -1.00 0.00
outer loop
vertex 60 0 0
vertex 65 0 30
vertex 60 0 21
endloop
endfacet
facet normal 0.00 1.00 0.00
outer loop
vertex 65 100 0
vertex 60 100 0
vertex 60 100 14
endloop
endfacet
facet normal 0.00 1.00 0.00
outer loop
vertex 65 100 0
vertex 60 100 14
vertex 65 100 10
endloop
endfacet
facet normal 0.00 -1.00 0.00
outer loop
vertex 65 0 0
vertex 70 0 0
vertex 70 0 37
endloop
endfacet
facet normal 0.00 -1.00 0.00
outer loop
vertex 65 0 0
vertex 70 0 37
vertex 65 0 30
endloop
endfacet
facet normal 0.00 1.00 0.00
outer loop
vertex 70 100 0
vertex 65 100 0
vertex 65 100 10
endloop
endfacet
facet normal 0.00 1.00 0.00
outer loop
vertex 70 100 0
vertex 65 100 10
vertex 70 100 9
endloop
endfacet
facet normal 0.00 -1.00 0.00
outer loop
vertex 70 0 0
vertex 75 0 0
vertex 75 0 35
endloop
endfacet
facet normal 0.00 -1.00 0.00
outer loop
vertex 70 0 0
vertex 75 0 35
vertex 70 0 37
endloop
endfacet
facet normal 0.00 1.00 0.00
outer loop
vertex 75 100 0
vertex 70 100 0
vertex 70 100 9
endloop
endfacet
facet normal 0.00 1.00 0.00
outer loop
vertex 75 100 0
vertex 70 100 9
vertex 75 100 9
endloop
endfacet
facet normal 0.00 -1.00 0.00
outer loop
vertex 75 0 0
vertex 80 0 0
vertex 80 0 30
endloop
endfacet
facet normal 0.00 -1.00 0.00
outer loop
vertex 75 0 0
vertex 80 0 30
vertex 75 0 35
endloop
endfacet
facet normal 0.00 1.00 0.00
outer loop
vertex 80 100 0
vertex 75 100 0
vertex 75 100 9
endloop
endfacet
facet normal 0.00 1.00 0.00
outer loop
vertex 80 100 0
vertex 75 100 9
vertex 80 100 9
endloop
endfacet
facet normal 0.00 -1.00 0.00
outer loop
vertex 80 0 0
vertex 85 0 0
vertex 85 0 23
endloop
endfacet
facet normal 0.00 -1.00 0.00
outer loop
vertex 80 0 0
vertex 85 0 23
vertex 80 0 30
endloop
endfacet
facet normal 0.00 1.00 0.00
outer loop
vertex 85 100 0
vertex 80 100 0
vertex 80 100 9
endloop
endfacet
facet normal 0.00 1.00 0.00
outer loop
vertex 85 100 0
vertex 80 100 9
vertex 85 100 8
endloop
endfacet
facet normal 0.00 -1.00 0.00
outer loop
vertex 85 0 0
vertex 90 0 0
vertex 90 0 20
endloop
endfacet
facet normal 0.00 -1.00 0.00
outer loop
vertex 85 0 0
vertex 90 0 20
vertex 85 0 23
endloop
endfacet
facet normal 0.00 1.00 0.00
outer loop
vertex 90 100 0
vertex 85 100 0
vertex 85 100 8
endloop
endfacet
facet normal 0.00 1.00 0.00
outer loop
vertex 90 100 0
vertex 85 100 8
vertex 90 100 9
endloop
endfacet
facet normal 0.00 -1.00 0.00
outer loop
vertex 90 0 0
vertex 95 0 0
vertex 95 0 17
endloop
endfacet
facet normal 0.00 -1.00 0.00
outer loop
vertex 90 0 0
vertex 95 0 17
vertex 90 0 20
endloop
endfacet
facet normal 0.00 1.00 0.00
outer loop
vertex 95 100 0
vertex 90 100 0
vertex 90 100 9
endloop
endfacet
facet normal 0.00 1.00 0.00
outer loop
vertex 95 100 0
vertex 90 100 9
vertex 95 100 8
endloop
endfacet
facet normal 0.00 -1.00 0.00
outer loop
vertex 95 0 0
vertex 100 0 0
vertex 100 0 13
endloop
endfacet
facet normal 0.00 -1.00 0.00
outer loop
vertex 95 0 0
vertex 100 0 13
vertex 95 0 17
endloop
endfacet
facet normal 0.00 1.00 0.00
outer loop
vertex 100 100 0
vertex 95 100 0
vertex 95 100 8
endloop
endfacet
facet normal 0.00 1.00 0.00
outer loop
vertex 100 100 0
vertex 95 100 8
vertex 100 100 7
endloop
endfacet
facet normal 0.00 -1.00 0.00
outer loop
vertex 100 0 0
vertex 105 0 0
vertex 105 0 12
endloop
endfacet
facet normal 0.00 -1.00 0.00
outer loop
vertex 100 0 0
vertex 105 0 12
vertex 100 0 13
endloop
endfacet
facet normal 0.00 1.00 0.00
outer loop
vertex 105 100 0
vertex 100 100 0
vertex 100 100 7
endloop
endfacet
facet normal 0.00 1.00 0.00
outer loop
vertex 105 100 0
vertex 100 100 7
vertex 105 100 7
endloop
endfacet
facet normal 0.00 -1.00 0.00
outer loop
vertex 105 0 0
vertex 110 0 0
vertex 110 0 9
endloop
endfacet
facet normal 0.00 -1.00 0.00
outer loop
vertex 105 0 0
vertex 110 0 9
vertex 105 0 12
endloop
endfacet
facet normal 0.00 1.00 0.00
outer loop
vertex 110 100 0
vertex 105 100 0
vertex 105 100 7
endloop
endfacet
facet normal 0.00 1.00 0.00
outer loop
vertex 110 100 0
vertex 105 100 7
vertex 110 100 7
endloop
endfacet
facet normal -1.00 0.00 0.00
outer loop
vertex 0 4 0
vertex 0 0 0
vertex 0 0 7
endloop
endfacet
facet normal -1.00 0.00 0.00
outer loop
vertex 0 4 0
vertex 0 0 7
vertex 0 4 8
endloop
endfacet
facet normal 1.00 0.00 0.00
outer loop
vertex 110 0 0
vertex 110 4 0
vertex 110 4 11
endloop
endfacet
facet normal 1.00 0.00 0.00
outer loop
vertex 110 0 0
vertex 110 4 11
vertex 110 0 9
endloop
endfacet
facet normal -1.00 0.00 0.00
outer loop
vertex 0 8 0
vertex 0 4 0
vertex 0 4 8
endloop
endfacet
facet normal -1.00 0.00 0.00
outer loop
vertex 0 8 0
vertex 0 4 8
vertex 0 8 6
endloop
endfacet
facet normal 1.00 0.00 0.00
outer loop
vertex 110 4 0
vertex 110 8 0
vertex 110 8 9
endloop
endfacet
facet normal 1.00 0.00 0.00
outer loop
vertex 110 4 0
vertex 110 8 9
vertex 110 4 11
endloop
endfacet
facet normal -1.00 0.00 0.00
outer loop
vertex 0 12 0
vertex 0 8 0
vertex 0 8 6
endloop
endfacet
facet normal -1.00 0.00 0.00
outer loop
vertex 0 12 0
vertex 0 8 6
vertex 0 12 7
endloop
endfacet
facet normal 1.00 0.00 0.00
outer loop
vertex 110 8 0
vertex 110 12 0
vertex 110 12 10
endloop
endfacet
facet normal 1.00 0.00 0.00
outer loop
vertex 110 8 0
vertex 110 12 10
vertex 110 8 9
endloop
endfacet
facet normal -1.00 0.00 0.00
outer loop
vertex 0 16 0
vertex 0 12 0
vertex 0 12 7
endloop
endfacet
facet normal -1.00 0.00 0.00
outer loop
vertex 0 16 0
vertex 0 12 7
vertex 0 16 7
endloop
endfacet
facet normal 1.00 0.00 0.00
outer loop
vertex 110 12 0
vertex 110 16 0
vertex 110 16 8
endloop
endfacet
facet normal 1.00 0.00 0.00
outer loop
vertex 110 12 0
vertex 110 16 8
vertex 110 12 10
endloop
endfacet
facet normal -1.00 0.00 0.00
outer loop
vertex 0 20 0
vertex 0 16 0
vertex 0 16 7
endloop
endfacet
facet normal -1.00 0.00 0.00
outer loop
vertex 0 20 0
vertex 0 16 7
vertex 0 20 7
endloop
endfacet
facet normal 1.00 0.00 0.00
outer loop
vertex 110 16 0
vertex 110 20 0
vertex 110 20 8
endloop
endfacet
facet normal 1.00 0.00 0.00
outer loop
vertex 110 16 0
vertex 110 20 8
vertex 110 16 8
endloop
endfacet
facet normal -1.00 0.00 0.00
outer loop
vertex 0 24 0
vertex 0 20 0
vertex 0 20 7
endloop
endfacet
facet normal -1.00 0.00 0.00
outer loop
vertex 0 24 0
vertex 0 20 7
vertex 0 24 7
endloop
endfacet
facet normal 1.00 0.00 0.00
outer loop
vertex 110 20 0
vertex 110 24 0
vertex 110 24 10
endloop
endfacet
facet normal 1.00 0.00 0.00
outer loop
vertex 110 20 0
vertex 110 24 10
vertex 110 20 8
endloop
endfacet
facet normal -1.00 0.00 0.00
outer loop
vertex 0 28 0
vertex 0 24 0
vertex 0 24 7
endloop
endfacet
facet normal -1.00 0.00 0.00
outer loop
vertex 0 28 0
vertex 0 24 7
vertex 0 28 7
endloop
endfacet
facet normal 1.00 0.00 0.00
outer loop
vertex 110 24 0
vertex 110 28 0
vertex 110 28 8
endloop
endfacet
facet normal 1.00 0.00 0.00
outer loop
vertex 110 24 0
vertex 110 28 8
vertex 110 24 10
endloop
endfacet
facet normal -1.00 0.00 0.00
outer loop
vertex 0 32 0
vertex 0 28 0
vertex 0 28 7
endloop
endfacet
facet normal -1.00 0.00 0.00
outer loop
vertex 0 32 0
vertex 0 28 7
vertex 0 32 7
endloop
endfacet
facet normal 1.00 0.00 0.00
outer loop
vertex 110 28 0
vertex 110 32 0
vertex 110 32 8
endloop
endfacet
facet normal 1.00 0.00 0.00
outer loop
vertex 110 28 0
vertex 110 32 8
vertex 110 28 8
endloop
endfacet
facet normal -1.00 0.00 0.00
outer loop
vertex 0 36 0
vertex 0 32 0
vertex 0 32 7
endloop
endfacet
facet normal -1.00 0.00 0.00
outer loop
vertex 0 36 0
vertex 0 32 7
vertex 0 36 7
endloop
endfacet
facet normal 1.00 0.00 0.00
outer loop
vertex 110 32 0
vertex 110 36 0
vertex 110 36 9
endloop
endfacet
facet normal 1.00 0.00 0.00
outer loop
vertex 110 32 0
vertex 110 36 9
vertex 110 32 8
endloop
endfacet
facet normal -1.00 0.00 0.00
outer loop
vertex 0 40 0
vertex 0 36 0
vertex 0 36 7
endloop
endfacet
facet normal -1.00 0.00 0.00
outer loop
vertex 0 40 0
vertex 0 36 7
vertex 0 40 8
endloop
endfacet
facet normal 1.00 0.00 0.00
outer loop
vertex 110 36 0
vertex 110 40 0
vertex 110 40 10
endloop
endfacet
facet normal 1.00 0.00 0.00
outer loop
vertex 110 36 0
vertex 110 40 10
vertex 110 36 9
endloop
endfacet
facet normal -1.00 0.00 0.00
outer loop
vertex 0 44 0
vertex 0 40 0
vertex 0 40 8
endloop
endfacet
facet normal -1.00 0.00 0.00
outer loop
vertex 0 44 0
vertex 0 40 8
vertex 0 44 7
endloop
endfacet
facet normal 1.00 0.00 0.00
outer loop
vertex 110 40 0
vertex 110 44 0
vertex 110 44 8
endloop
endfacet
facet normal 1.00 0.00 0.00
outer loop
vertex 110 40 0
vertex 110 44 8
vertex 110 40 10
endloop
endfacet
facet normal -1.00 0.00 0.00
outer loop
vertex 0 48 0
vertex 0 44 0
vertex 0 44 7
endloop
endfacet
facet normal -1.00 0.00 0.00
outer loop
vertex 0 48 0
vertex 0 44 7
vertex 0 48 6
endloop
endfacet
facet normal 1.00 0.00 0.00
outer loop
vertex 110 44 0
vertex 110 48 0
vertex 110 48 7
endloop
endfacet
facet normal 1.00 0.00 0.00
outer loop
vertex 110 44 0
vertex 110 48 7
vertex 110 44 8
endloop
endfacet
facet normal -1.00 0.00 0.00
outer loop
vertex 0 52 0
vertex 0 48 0
vertex 0 48 6
endloop
endfacet
facet normal -1.00 0.00 0.00
outer loop
vertex 0 52 0
vertex 0 48 6
vertex 0 52 7
endloop
endfacet
facet normal 1.00 0.00 0.00
outer loop
vertex 110 48 0
vertex 110 52 0
vertex 110 52 8
endloop
endfacet
facet normal 1.00 0.00 0.00
outer loop
vertex 110 48 0
vertex 110 52 8
vertex 110 48 7
endloop
endfacet
facet normal -1.00 0.00 0.00
outer loop
vertex 0 56 0
vertex 0 52 0
vertex 0 52 7
endloop
endfacet
facet normal -1.00 0.00 0.00
outer loop
vertex 0 56 0
vertex 0 52 7
vertex 0 56 8
endloop
endfacet
facet normal 1.00 0.00 0.00
outer loop
vertex 110 52 0
vertex 110 56 0
vertex 110 56 9
endloop
endfacet
facet normal 1.00 0.00 0.00
outer loop
vertex 110 52 0
vertex 110 56 9
vertex 110 52 8
endloop
endfacet
facet normal -1.00 0.00 0.00
outer loop
vertex 0 60 0
vertex 0 56 0
vertex 0 56 8
endloop
endfacet
facet normal -1.00 0.00 0.00
outer loop
vertex 0 60 0
vertex 0 56 8
vertex 0 60 6
endloop
endfacet
facet normal 1.00 0.00 0.00
outer loop
vertex 110 56 0
vertex 110 60 0
vertex 110 60 7
endloop
endfacet
facet normal 1.00 0.00 0.00
outer loop
vertex 110 56 0
vertex 110 60 7
vertex 110 56 9
endloop
endfacet
facet normal -1.00 0.00 0.00
outer loop
vertex 0 64 0
vertex 0 60 0
vertex 0 60 6
endloop
endfacet
facet normal -1.00 0.00 0.00
outer loop
vertex 0 64 0
vertex 0 60 6
vertex 0 64 8
endloop
endfacet
facet normal 1.00 0.00 0.00
outer loop
vertex 110 60 0
vertex 110 64 0
vertex 110 64 8
endloop
endfacet
facet normal 1.00 0.00 0.00
outer loop
vertex 110 60 0
vertex 110 64 8
vertex 110 60 7
endloop
endfacet
facet normal -1.00 0.00 0.00
outer loop
vertex 0 68 0
vertex 0 64 0
vertex 0 64 8
endloop
endfacet
facet normal -1.00 0.00 0.00
outer loop
vertex 0 68 0
vertex 0 64 8
vertex 0 68 6
endloop
endfacet
facet normal 1.00 0.00 0.00
outer loop
vertex 110 64 0
vertex 110 68 0
vertex 110 68 7
endloop
endfacet
facet normal 1.00 0.00 0.00
outer loop
vertex 110 64 0
vertex 110 68 7
vertex 110 64 8
endloop
endfacet
facet normal -1.00 0.00 0.00
outer loop
vertex 0 72 0
vertex 0 68 0
vertex 0 68 6
endloop
endfacet
facet normal -1.00 0.00 0.00
outer loop
vertex 0 72 0
vertex 0 68 6
vertex 0 72 6
endloop
endfacet
facet normal 1.00 0.00 0.00
outer loop
vertex 110 68 0
vertex 110 72 0
vertex 110 72 8
endloop
endfacet
facet normal 1.00 0.00 0.00
outer loop
vertex 110 68 0
vertex 110 72 8
vertex 110 68 7
endloop
endfacet
facet normal -1.00 0.00 0.00
outer loop
vertex 0 76 0
vertex 0 72 0
vertex 0 72 6
endloop
endfacet
facet normal -1.00 0.00 0.00
outer loop
vertex 0 76 0
vertex 0 72 6
vertex 0 76 6
endloop
endfacet
facet normal 1.00 0.00 0.00
outer loop
vertex 110 72 0
vertex 110 76 0
vertex 110 76 7
endloop
endfacet
facet normal 1.00 0.00 0.00
outer loop
vertex 110 72 0
vertex 110 76 7
vertex 110 72 8
endloop
endfacet
facet normal -1.00 0.00 0.00
outer loop
vertex 0 80 0
vertex 0 76 0
vertex 0 76 6
endloop
endfacet
facet normal -1.00 0.00 0.00
outer loop
vertex 0 80 0
vertex 0 76 6
vertex 0 80 9
endloop
endfacet
facet normal 1.00 0.00 0.00
outer loop
vertex 110 76 0
vertex 110 80 0
vertex 110 80 11
endloop
endfacet
facet normal 1.00 0.00 0.00
outer loop
vertex 110 76 0
vertex 110 80 11
vertex 110 76 7
endloop
endfacet
facet normal -1.00 0.00 0.00
outer loop
vertex 0 84 0
vertex 0 80 0
vertex 0 80 9
endloop
endfacet
facet normal -1.00 0.00 0.00
outer loop
vertex 0 84 0
vertex 0 80 9
vertex 0 84 7
endloop
endfacet
facet normal 1.00 0.00 0.00
outer loop
vertex 110 80 0
vertex 110 84 0
vertex 110 84 7
endloop
endfacet
facet normal 1.00 0.00 0.00
outer loop
vertex 110 80 0
vertex 110 84 7
vertex 110 80 11
endloop
endfacet
facet normal -1.00 0.00 0.00
outer loop
vertex 0 88 0
vertex 0 84 0
vertex 0 84 7
endloop
endfacet
facet normal -1.00 0.00 0.00
outer loop
vertex 0 88 0
vertex 0 84 7
vertex 0 88 7
endloop
endfacet
facet normal 1.00 0.00 0.00
outer loop
vertex 110 84 0
vertex 110 88 0
vertex 110 88 7
endloop
endfacet
facet normal 1.00 0.00 0.00
outer loop
vertex 110 84 0
vertex 110 88 7
vertex 110 84 7
endloop
endfacet
facet normal -1.00 0.00 0.00
outer loop
vertex 0 92 0
vertex 0 88 0
vertex 0 88 7
endloop
endfacet
facet normal -1.00 0.00 0.00
outer loop
vertex 0 92 0
vertex 0 88 7
vertex 0 92 8
endloop
endfacet
facet normal 1.00 0.00 0.00
outer loop
vertex 110 88 0
vertex 110 92 0
vertex 110 92 7
endloop
endfacet
facet normal 1.00 0.00 0.00
outer loop
vertex 110 88 0
vertex 110 92 7
vertex 110 88 7
endloop
endfacet
facet normal -1.00 0.00 0.00
outer loop
vertex 0 96 0
vertex 0 92 0
vertex 0 92 8
endloop
endfacet
facet normal -1.00 0.00 0.00
outer loop
vertex 0 96 0
vertex 0 92 8
vertex 0 96 6
endloop
endfacet
facet normal 1.00 0.00 0.00
outer loop
vertex 110 92 0
vertex 110 96 0
vertex 110 96 7
endloop
endfacet
facet normal 1.00 0.00 0.00
outer loop
vertex 110 92 0
vertex 110 96 7
vertex 110 92 7
endloop
endfacet
facet normal -1.00 0.00 0.00
outer loop
vertex 0 100 0
vertex 0 96 0
vertex 0 96 6
endloop
endfacet
facet normal -1.00 0.00 0.00
outer loop
vertex 0 100 0
vertex 0 96 6
vertex 0 100 6
endloop
endfacet
facet normal 1.00 0.00 0.00
outer loop
vertex 110 96 0
vertex 110 100 0
vertex 110 100 7
endloop
endfacet
facet normal 1.00 0.00 0.00
outer loop
vertex 110 96 0
vertex 110 100 7
vertex 110 96 7
endloop
endfacet
facet normal 0.00 0.00 -1.00
outer loop
vertex 0 0 0
vertex 0 100 0
vertex 110 100 0
endloop
endfacet
facet normal 0.00 0.00 -1.00
outer loop
vertex 0 0 0
vertex 110 100 0
vertex 110 0 0
endloop
endfacet
endsolid winter
```

</details>

<div align="center">

### What I built it with

Press any tile to open the code where I used it.

<a href="https://github.com/shivani-sreejith-work/curavista/tree/main/step3_models"><img src="art/tool-python.svg" width="164" alt="Python"></a>
<a href="https://github.com/shivani-sreejith-work/curavista/tree/main/step2_store/questions"><img src="art/tool-sql.svg" width="164" alt="SQL"></a>
<a href="https://github.com/shivani-sreejith-work/curavista/blob/main/step1_collect_clean/1_hospital.py"><img src="art/tool-pandas.svg" width="164" alt="pandas"></a>
<a href="https://github.com/shivani-sreejith-work/curavista/blob/main/step3_models/3d_matching_and_notes/matching.py"><img src="art/tool-numpy.svg" width="164" alt="NumPy"></a>
<a href="https://github.com/shivani-sreejith-work/curavista/blob/main/step6_front_end/components/analyst/Landscape.tsx"><img src="art/tool-plotly.svg" width="164" alt="Plotly"></a>
<a href="https://github.com/shivani-sreejith-work/curavista/blob/main/step3_models/3b_patient_risk/risk.py"><img src="art/tool-scikit-learn.svg" width="164" alt="scikit-learn"></a>
<a href="https://github.com/shivani-sreejith-work/curavista/blob/main/step3_models/3a_forecast/lightgbm_model.py"><img src="art/tool-lightgbm.svg" width="164" alt="LightGBM"></a>
<a href="https://github.com/shivani-sreejith-work/curavista/blob/main/step3_models/3a_forecast/classic.py"><img src="art/tool-statsmodels.svg" width="164" alt="statsmodels"></a>
<a href="https://github.com/shivani-sreejith-work/curavista/blob/main/step3_models/3b_patient_risk/risk.py"><img src="art/tool-shap.svg" width="164" alt="SHAP"></a>
<a href="https://github.com/shivani-sreejith-work/curavista/blob/main/step4_model_choice/track.py"><img src="art/tool-mlflow.svg" width="164" alt="MLflow"></a>
<a href="https://github.com/shivani-sreejith-work/curavista/blob/main/step5_back_end/security.sql"><img src="art/tool-postgresql.svg" width="164" alt="PostgreSQL"></a>
<a href="https://github.com/shivani-sreejith-work/curavista/blob/main/step3_models/3d_matching_and_notes/notes_search.py"><img src="art/tool-pgvector.svg" width="164" alt="pgvector"></a>
<a href="https://github.com/shivani-sreejith-work/curavista/blob/main/step6_front_end/lib/duckdb.ts"><img src="art/tool-duckdb.svg" width="164" alt="DuckDB"></a>
<a href="https://github.com/shivani-sreejith-work/curavista/tree/main/dbt/models"><img src="art/tool-dbt.svg" width="164" alt="dbt"></a>
<a href="https://github.com/shivani-sreejith-work/curavista/blob/main/airflow/curavista_weekly.py"><img src="art/tool-airflow.svg" width="164" alt="Airflow"></a>
<a href="https://github.com/shivani-sreejith-work/curavista/blob/main/docker-compose.yml"><img src="art/tool-docker.svg" width="164" alt="Docker"></a>
<a href="https://github.com/shivani-sreejith-work/curavista/blob/main/step5_back_end/api.py"><img src="art/tool-fastapi.svg" width="164" alt="FastAPI"></a>
<a href="https://github.com/shivani-sreejith-work/curavista/tree/main/step6_front_end/app"><img src="art/tool-nextjs.svg" width="164" alt="Next.js"></a>
<a href="https://github.com/shivani-sreejith-work/curavista/tree/main/step6_front_end/components"><img src="art/tool-react.svg" width="164" alt="React"></a>
<a href="https://github.com/shivani-sreejith-work/curavista/blob/main/step6_front_end/lib/forecast.ts"><img src="art/tool-typescript.svg" width="164" alt="TypeScript"></a>
<a href="https://github.com/shivani-sreejith-work/curavista/blob/main/step3_models/3a_forecast/classic.py"><img src="art/tool-prophet.svg" width="164" alt="Prophet"></a>
<a href="https://github.com/shivani-sreejith-work/curavista/blob/main/step3_models/3a_forecast/chronos_model.py"><img src="art/tool-huggingface.svg" width="164" alt="Hugging Face"></a>
<a href="https://github.com/shivani-sreejith-work/curavista/blob/main/step5_back_end/test_api.py"><img src="art/tool-pytest.svg" width="164" alt="pytest"></a>
<a href="https://github.com/shivani-sreejith-work/curavista/tree/main/step6_front_end/tests"><img src="art/tool-playwright.svg" width="164" alt="Playwright"></a>
<a href="https://github.com/shivani-sreejith-work/curavista"><img src="art/tool-git.svg" width="164" alt="Git"></a>

### Up next

<a href="https://pytorch.org"><img src="art/next-pytorch.svg" width="164" alt="PyTorch"></a>
<a href="https://www.tensorflow.org"><img src="art/next-tensorflow.svg" width="164" alt="TensorFlow"></a>
<a href="https://www.langchain.com"><img src="art/next-langchain.svg" width="164" alt="LangChain"></a>
<a href="https://huggingface.co/learn/llm-course"><img src="art/next-rag.svg" width="164" alt="LLMs and RAG"></a>
<a href="https://opencv.org"><img src="art/next-opencv.svg" width="164" alt="OpenCV"></a>
<a href="https://spark.apache.org"><img src="art/next-spark.svg" width="164" alt="Spark"></a>
<a href="https://www.snowflake.com"><img src="art/next-snowflake.svg" width="164" alt="Snowflake"></a>
<a href="https://aws.amazon.com"><img src="art/next-aws.svg" width="164" alt="AWS"></a>
<a href="https://cloud.google.com"><img src="art/next-gcloud.svg" width="164" alt="Google Cloud"></a>
<a href="https://docs.github.com/actions"><img src="art/next-actions.svg" width="164" alt="GitHub Actions"></a>
<a href="https://www.tableau.com"><img src="art/next-tableau.svg" width="164" alt="Tableau"></a>
<a href="https://powerbi.microsoft.com"><img src="art/next-powerbi.svg" width="164" alt="Power BI"></a>
<a href="https://matplotlib.org"><img src="art/next-matplotlib.svg" width="164" alt="Matplotlib"></a>
<a href="https://streamlit.io"><img src="art/next-streamlit.svg" width="164" alt="Streamlit"></a>
<a href="https://www.r-project.org"><img src="art/next-r.svg" width="164" alt="R"></a>

<sub>Everything here is drawn from real numbers in <a href="https://github.com/shivani-sreejith-work/curavista">Curavista</a>. The patients in it are made up. <a href="make">See how this page is made</a>.</sub>

</div>
