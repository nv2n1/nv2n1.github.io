---
title: "extend(1)"
name: "extend"
section: "1"
letter: "e"
url: "/docs/linux/man/1-extend/"
description: "extend – produce an extended elevation"
---

<p>extend – produce an extended elevation</p> <h2>SYNOPSIS</h2>
<pre><code>extend [--survey=SURVEY] [--specfile=ESPEC_FILE] [--show-breaks] INPUT_FILE [OUTPUT_3D_FILE]</code></pre><h2>DESCRIPTION</h2>
<p><b>INPUT_FILE</b> can be a Survex <b>.3d</b> file, a Compass <b>.plt</b> file or a CMAP <b>.sht</b> file (all Survex programs which read <b>.3d</b> files can also transparently handle these formats).</p>
<p>If no <b>--specfile</b> option (or short option <b>-p</b>) is given, extend starts with the highest station marked as an entrance which has at least one underground survey leg attached to it. If there are no such stations, the highest deadend station in the survey (or the highest station if there are no deadends) is used. Extend puts the first station on the left, then folds each leg out individually to the right, breaking loops arbitrarily (usually at junctions).</p>
<p>If the output filename is not specified, extend bases the output filename on the input filename, but replacing the extension with <b>_extend.3d</b>. For example, <b>extend deep_pit.3d</b> produces an extended elevation called <b>deep_pit_extend.3d</b>.</p>
<p>The <b>--survey=</b><i>SURVEY</i> option (short option <b>-s</b>) restricts processing to the survey <i>SURVEY</i> including any sub-surveys.</p>
<p>If you pass <b>--show-breaks</b> (short option <b>-b</b>) then a leg flagged as &quot;surface survey&quot; will be added between each point at which a loop has been broken - this can be very useful for visualising the result in aven.</p>
<p>This approach suffices for simple caves or sections of cave, but for more complicated situations human intervention is required. More complex sections of cave can be handled with a specfile giving directions to switch the direction of extension between left and right, to explicitly specify the start station, or to break the extension at particular stations or legs.</p>
<p>The specfile is in a format similar to cavern's data format:</p> 
<pre>; This is a comment
; start the elevation at station entrance.a
*start entrance.a  ;this is a comment after a command
; start extending leftwards from station half-way-down.5
*eleft half-way-down.5
; change direction of extension at further-down.8
*eswap further-down.8
; extend right from further-down.junction, but only for
; the leg joining it to very-deep.1, other legs continuing
; as before
*eright further-down.junction  very-deep.1
; break the survey at station side-loop.4
*break side-loop.4
; break survey at station side-loop.junction but only
; for leg going to complex-loop.2
*break side-loop.junction complex-loop.2
</pre>
<p>This approach requires some trial and error, but gives useful results for many caves. The most complex systems would benefit from an interactive interface to select and view the breaks and switches of direction.</p> <h2>SEE ALSO</h2>
<p><b>aven</b>(1), <b>cavern</b>(1), <b>diffpos</b>(1), <b>dump3d</b>(1), <b>sorterr</b>(1), <b>survexport</b>(1)</p> <h2>Copyright</h2>
<p>1998-2025</p>
