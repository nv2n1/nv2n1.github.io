---
title: "mrcal-cull-corners(1)"
name: "mrcal-cull-corners"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mrcal-cull-corners/"
description: "mrcal-cull-corners – Filters a corners.vnl on stdin to cut out some points"
---

<p>mrcal-cull-corners – Filters a corners.vnl on stdin to cut out some points</p> <h2>SYNOPSIS</h2>
<pre><code>  $ &lt; corners.vnl mrcal-cull-corners --cull-left-of 1000 &gt; corners.culled.vnl</code></pre><h2>DESCRIPTION</h2>
<p>This tool reads a set of corner detections on stdin, throws some of them out, and writes the result to stdout. This is useful for testing and evaluating the performance of the mrcal calibration tools.</p>
<p>The specific operation of this tool is defined on which --cull-... option is given. Exactly one is required:</p>

<pre>  --cull-left-of X: throw away all corner observations to the left of the given
    X coordinate
  --cull-rad-off-center D: throw away all corner observations further than D
    away from the center. --imagersize or --where must be given also so that we
    know where the center is. If D &lt; 0: we cull the points -D or closer to the
    corners: we use a radius of sqrt(width^2 + height^2)/2. - abs(D)
  --cull-random-observations-ratio R: throws away a ratio R object observations
    at random. To throw out half of all object observations, pass R = 0.5.
    --object-width-n and --object-height-n are then required to make the parsing
    work
</pre>
<p>--cull-left-of X and --cull-rad-off-center throw out individual points. This is <br/> done by keeping the point in the output data stream, but setting its <br/> decimation level to '-'. The downstream tools then know to ignore those points</p>
<p>--cull-random-observations-ratio throws out whole object observations, not just <br/> individual points. These removed observations do not appear in the output data <br/> stream at all</p>
<p>This tool exists primarily for testing, and probably you don't want to use it. The filtering is crude, and the tool might report chessboard observations with very few remaining points. You PROBABLY want to post-process the output to keep only observations with enough points. For instance:</p>

<pre>  mrcal-cull-corners ... &gt; culled-raw.vnl
  vnl-join --vnl-sort - -j filename culled-raw.vnl \
     &lt;(&lt; culled-raw.vnl vnl-filter -p filename --has level |
                        vnl-uniq -c |
                        vnl-filter 'count &gt; 20' -p filename ) \
  &gt; culled.vnl
</pre> <h2>OPTIONS</h2> <h3>OPTIONAL ARGUMENTS</h3>
<pre>  -h, --help            show this help message and exit
  --object-width-n OBJECT_WIDTH_N
                        How many points the calibration board has per
                        horizontal side. This is required if --cull-random-
                        observation-ratio
  --object-height-n OBJECT_HEIGHT_N
                        How many points the calibration board has per vertical
                        side. If omitted, I assume a square object and use the
                        same value as --object-width-n
  --imagersize IMAGERSIZE IMAGERSIZE
                        Size of the imager. If --cull-rad-off-center is given:
                        we require --imagersize or --where
  --cull-left-of CULL_LEFT_OF
                        Throw out all observations with x &lt; the given value.
                        Exclusive with the other --cull-... options
  --cull-rad-off-center CULL_RAD_OFF_CENTER
                        Throw out all points that appear outside the given
                        radius from the --where of the imager. Exclusive with
                        the other --cull-... options. If given: we require
                        --imagersize or --where
  --cull-rad-off-center-board CULL_RAD_OFF_CENTER_BOARD
                        Throw out all observations beyond the given radius
                        from the center of the board. The units are &quot;board
                        squares&quot;. Requires --objects-width-n
  --cull-random-observations-ratio CULL_RANDOM_OBSERVATIONS_RATIO
                        Throw out a random number of board observations. The
                        ratio of observations is given as the argument. 1.0 =
                        throw out ALL the observations; 0.0 = throw out NONE
                        of the observations. Exclusive with the other
                        --cull-... options. Requires --objects-width-n
  --where WHERE WHERE   Used with --cull-rad-off-center. Specifies the
                        location of the &quot;center&quot; point. If omitted, we use the
                        center of the imager. May NOT be given if --cull-rad-
                        off-center &lt; 0. If --cull-rad-off-center is given: we
                        require --imagersize or --where
  --filename FILENAME   Apply the filtering only to observations where the
                        filename matches the given regex. May be given
                        multiple times: filenames that match ANY of the given
                        regexen are culled. If omitted, we cull ALL the
                        observations. Exclusive with --cull-random-
                        observations-ratio
</pre> <h2>REPOSITORY</h2>
<p>&lt;https://www.github.com/dkogan/mrcal&gt;</p> <h2>AUTHOR</h2>
<p>Dima Kogan, &quot;&lt;dima@secretsauce.net&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2017-2023 California Institute of Technology (&quot;Caltech&quot;). U.S. Government sponsorship acknowledged. All rights reserved.</p>
<p>Licensed under the Apache License, Version 2.0 (the &quot;License&quot;); You may obtain a copy of the License at</p>

<pre>    http://www.apache.org/licenses/LICENSE-2.0
</pre>
