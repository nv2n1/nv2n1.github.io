---
title: "clmmeet(1)"
name: "clmmeet"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clmmeet/"
description: "clm_meet – compute the intersection of a set of clusterings."
---

<p>clm_meet – compute the intersection of a set of clusterings.</p>
<p>clmmeet is not in actual fact a program. This manual page documents the behaviour and options of the clm program when invoked in mode <i>meet</i>. The options <b>-h</b>, <b>--apropos</b>, <b>--version</b>, <b>-set</b>, <b>--nop</b> are accessible in all <b>clm</b> modes. They are described in the <b>clm</b> manual page.</p> <h2>SYNOPSIS</h2>
<pre><code>clm meet [-o fname (output file name)] [-h (print synopsis, exit)] [--apropos (print synopsis, exit)] [--version (print version, exit)] &lt;file name&gt;+</code></pre><h2>DESCRIPTION</h2><p><b>clm meet</b> computes the intersection of a set of clusterings, that is, the largest clustering that is a subclustering of all the clusterings in the set. It stores the intersection (or meet) in the argument to the <b>-o</b> flag, which must be the first option given. All remaining arguments are interpreted as names of files containing clusterings in mcl format (see <b>mcxio(5)</b>), which must all pertain to a set of the same cardinality.</p>
<p>This utility can be useful in measuring (in conjunction with <b>clm dist</b>) the consistency of a set of clusterings at different levels of granularity - if the meet of all those clusterings is close to being a subclustering of each of them, consistency is good. See <b>clm dist</b> for an example.</p> <h2>OPTIONS</h2><p> <br/> <b>-o</b> fname (<i>output file name</i>) <br/> <br/>
</p> <h2>AUTHOR</h2><p>Stijn van Dongen.</p> <h2>SEE ALSO</h2><p><b>mclfamily(7)</b> for an overview of all the documentation and the utilities in the mcl family.</p>
