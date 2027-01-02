---
title: "evolvotron_mutate(1)"
name: "evolvotron_mutate"
section: "1"
letter: "e"
url: "/docs/linux/man/1-evolvotron_mutate/"
description: "evolvotron_mutate – Render an evolvotron function tree to an image."
---

<p>evolvotron_mutate – Render an evolvotron function tree to an image.</p>
 <h2>SYNOPSIS</h2>
<p>evolvotron_mutate &lt; function_in.xml &gt; function_out.xml</p><p>evolvotron_mutate -g &gt; function_out.xml</p><h2>DESCRIPTION</h2>
<p><b>evolvotron_mutate</b> either mutates an existing image function read from standard input, or (with the -g option) creates a new image function. In either case the output image function is written to standard output.</p>
<p>The mutation parameters and function weightings are the same as used by <b>evolvotron</b> in its default reset state.</p>
<p>See the evolvotron user manual (accessible from the evolvotron application's Help menu) for more information on image functions.</p>
 <h2>COMMANDLINE OPTIONS</h2>
<dl> 
<dt><b>-g, --genesis</b></dt> 
<dd>Specifies that no function should be read from standard input. The output function is created at random.  </dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display information on command line arguments and exit.  </dd> 
<dt><b>-l, --linear</b></dt> 
<dd>Created functions (if they are rendered as animations) will sweep z linearly (rather than sinusoidally).  </dd> 
<dt><b>-p, --spheremap</b></dt> 
<dd>Created functions will be tagged as spheremaps.  </dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Enables some additional logging to standard error.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>evolvotron_mutate -g | tee function0.xml | evolvotron_render function0.ppm</p>
<p>evolvtron_mutate &lt; function0.xml &gt; function1.xml</p>
 <h2>AUTHOR</h2>
<p><b>evolvotron_mutate</b> was written by Tim Day (www.timday.com) and is released under the conditions of the GNU General Public License. See the file LICENSE supplied with the source code for details.</p>
 <h2>SEE ALSO</h2>
<p>evolvotron(1), evolvotron_render(1)</p>
