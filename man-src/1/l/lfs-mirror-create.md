---
title: "lfs-mirror-create(1)"
name: "lfs-mirror-create"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lfs-mirror-create/"
description: "lfs-mirror-create – create a mirrored file or directory"
---

<p>lfs-mirror-create – create a mirrored file or directory</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lfs mirror create</code></td> <td><b>--mirror-count</b>|<b>-N</b>[<i>MIRROR_COUNT</i>] [<i>SETSTRIPE_OPTIONS</i>|[<b>--flags</b>=<i>FLAGS</i>]] ... <i>FILENAME</i>|<i>DIRECTORY</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This command creates a mirrored file or directory specified by the path name <i>FILENAME</i> or <i>DIRECTORY</i>.</p>
<p>The <b>--mirror-count</b>|<b>-N</b> parameter is required and indicates how many mirrors that have the same layout will be created. It can be repeated multiple times to separate mirrors that have different layouts. The <i>MIRROR_COUNT</i> argument is optional and defaults to 1 if it's not specified; if specified, it must follow the option without a space.</p>
<p>The <i>SETSTRIPE_OPTIONS</i> specify the specific layout for the mirror. It can be a plain layout with specific striping pattern or a composite layout like Progressive File Layout (PFL) (see <b>lfs-setstripe</b>(1)). If <i>SETSTRIPE_OPTIONS</i> are not specified, then the stripe options inherited from the previous component will be used. If there is no previous component, then the <i>STRIPE_COUNT</i> and <i>STRIPE_SIZE</i> options inherited from filesystem-wide default values will be used, and OST <i>POOL_NAME</i> inherited from parent directory will be used.</p>
<p>If no option is specified, then the command will return an error.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-N</b>, <b>--mirror-count</b>[<i>MIRROR_COUNT</i><b><i>]</i></b></dt> 
<dd>The number of mirrors that have the same layout to be created. The option can be repeated multiple times to separate mirrors that have different layouts. The <i>MIRROR_COUNT</i> argument is optional and defaults to 1 if it's not specified; if specified, it must follow the option without a space.</dd> 
<dt><i>SETSTRIPE_OPTIONS</i></dt> 
<dd>The layout of one mirror. The options are the same as those for <b>lfs-setstripe</b>(1) command. If <i>SETSTRIPE_OPTIONS</i> are not specified, then the stripe options inherited from the previous component will be used.</dd> 
<dt><b>--flags</b>=<i>FLAGS</i></dt> 
<dd>Where available <i>FLAGS</i> are as follows:</dd>
</dl> <dl> 
<dt><b>prefer</b></dt> 
<dd>is supported in mirror creation. This flag will be set to all components that belong to ths corresponding mirror. The <b>prefer</b> flag gives hint to Lustre for which mirrors should be used to serve I/O. When a mirrored file is being read, the component(s) with <b>prefer</b> are likely to be picked to serve the read; and when a mirrored file is prepared to be written, the MDT will tend to choose the component with <b>prefer</b> flag set and stale the other components with overlapping extents. This flag just provides a hint to Lustre, which means Lustre may still choose mirrors without this flag set, for instance, if all preferred mirrors are unavailable when the I/O occurs. This flag could be set on multiple components.</dd>
</dl>
<p>Please note that this flag will be set to all components that belong to the corresponding mirror. There also exists option <b>--comp-flags</b> that can be set to individual components at mirror creation time.</p> <h2>EXAMPLES</h2>
<p>Create a mirrored file with 2 mirrors. Each mirror has the same default striping pattern with <i>STRIPE_COUNT</i> and <i>STRIPE_SIZE</i> inherited from filesystem-wide default values, and OST <i>POOL_NAME</i> inherited from parent directory:</p> <pre><b># lfs mirror create -N2 /mnt/lustre/file1</b>
</pre> <p>Create a mirrored directory with 2 PFL mirrors. Each mirror has the same specified PFL layout:</p> <pre><b># lfs mirror create -N2 -E 1M -E eof -c -1 /mnt/lustre/dir1</b>
</pre> <p>Create a mirrored file with 3 PFL mirrors. Each mirror has the same specified PFL layout:</p> <pre><b># lfs mirror create -N3 -E 1M -c 1 -E 32M -c 4 -S 16M -E eof -c -1 /mnt/lustre/file1</b>
</pre> <p>Create a mirrored file with 3 plain layout mirrors. The first mirror has a single stripe and 4MB stripe size. The second mirror has two stripes and locates on OSTs with indices 2 and 3 allocated from the <b>flash</b> OST pool. It also has 4MB stripe size inherited from the first mirror. The third mirror has two stripes and 4MB stripe size inherited from the previous mirror, and also has inherited OST <i>POOL_NAME</i> from parent directory:</p> <pre><b># lfs mirror create -N -c 1 -S 4M -N -c 2 -o 2,3 -p flash -N -p none /mnt/lustre/file1</b>
</pre> <p>Create a mirrored file with 5 PFL mirrors. The first and second mirrors have the same PFL layout, and both of the components are allocated from the <b>flash</b> OST pool. Also, flag <b>prefer</b> is applied to all the components of the first two mirrors, which tells the client to read data from those components whenever they are available.</p>
<p>The last three mirrors have the same PFL layout, and each of these components have a stripe size of 16MB and use OSTs in the <b>archive</b> pool. However, the flag <b>prefer</b> is only applied to the first component of each mirror:</p> <pre><b># lfs mirror create -N2 -E 4M -c 2 --pool flash --flags prefer -E eof -c 4 -N3 -E 16M -c 4 -S 16M --pool archive --comp-flags=prefer -E eof -c -1 /mnt/lustre/file1</b>
</pre> <h2>AVAILABILITY</h2>
<p>The <b>lfs mirror create</b> command is part of the <b>lustre</b>(7) filesystem package since release 2.11.0</p> <h2>SEE ALSO</h2>
<p><b>lfs</b>(1), <b>lfs-mirror-delete</b>(1), <b>lfs-mirror-extend</b>(1), <b>lfs-mirror-resync</b>(1), <b>lfs-mirror-split</b>(1), <b>lfs-mirror-verify</b>(1), <b>lfs-setstripe</b>(1)</p>
