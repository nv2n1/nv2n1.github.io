---
title: "sourcefuncsize(1)"
name: "sourcefuncsize"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sourcefuncsize/"
description: "sourcefuncsize – statistical analysis of code"
---

<p>sourcefuncsize – statistical analysis of code</p> <h2>Syntax</h2>
<p><b>sourcefuncsize</b> [<b>-bcelvx</b>]</p> <h2>Description</h2>
<p>sourcefuncsize shows the (textual) size of each function. For C/C++ only.</p> <h2>Options</h2>
<dl> 
<dt><b>-b</b></dt> 
<dd>Sort by bytes consumed (default).</dd> 
<dt><b>-c</b></dt> 
<dd>Show classification with color.</dd> 
<dt><b>-e</b></dt> 
<dd>Report global-scope empty lines when -x is selected.</dd> 
<dt><b>-ee</b></dt> 
<dd>Count empty lines within functions to the global-scope empty lines.</dd> 
<dt><b>-l</b></dt> 
<dd>Sort by lines consumed.</dd> 
<dt><b>-v</b></dt> 
<dd>Shows file lines, function names, cumulative function lines and classification.</dd> 
<dt><b>-x</b></dt> 
<dd>Extended classification. By default there is only &quot;function&quot; or &quot;outside a function&quot;, with -x you also get &quot;Comment&quot;, &quot;Preprocessor&quot;.</dd>
</dl> <h2>Examples</h2>
<pre>$ <b>sourcefuncsize &lt;src/octl.c&gt;</b>
 BYTES            LINES           FUNCTION
  3775( 15.22%)     112( 14.95%)  play
  3451( 13.92%)      93( 12.42%)  playrec_getopt
  3146( 12.69%)     104( 13.89%)  [Other data]
  3101( 12.50%)     103( 13.75%)  mixer_proc_ctl
  2999( 12.09%)      86( 11.48%)  record
  2047(  8.25%)      63(  8.41%)  playrec_setopt
  1982(  7.99%)      47(  6.28%)  mixer
   974(  3.93%)      30(  4.01%)  mixer_proc
   850(  3.43%)      30(  4.01%)  mixer_write_recsrc
   787(  3.17%)      25(  3.34%)  mixer_display_all
   756(  3.05%)      17(  2.27%)  main
   338(  1.36%)      15(  2.00%)  sighandler
   327(  1.32%)      13(  1.74%)  mixer_inst_dev
   267(  1.08%)      11(  1.47%)  mixer_read_recsrc</pre> <h2>See also</h2>
<p><b>hxtools</b>(7)</p>
