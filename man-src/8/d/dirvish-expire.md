---
title: "dirvish-expire(8)"
name: "dirvish-expire"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dirvish-expire/"
description: "dirvish-expire – delete expired dirvish images"
---

<p>dirvish-expire – delete expired dirvish images</p> <h2>SYNOPSIS</h2>
<pre><code>dirvish-expire[OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Delete dirvish image trees or whole images that have expired.</p>
<p>Each image <b>summary</b> file is checked for the <b>Expire:</b> field. If that field indicates the image has expired <b>dirvish-expire</b> will delete that image from the vault.</p>
<p>By default all subdirectories of all banks will be treated as vaults and all directories therein except the one named <b>dirvish</b> will be checked for summary files.</p>
<p>The removal of an image will have no effect on other images.</p>
<p><b>Dirvish-expire</b> will not delete an image unless it finds at least one image in that branch that has an intact image tree and <b>Status: success</b> in the summary that is not expired.</p> <h2>OPTIONS</h2>
<p>Each option on the command line may be specified any number of times. Those options that support lists in the config files will accumulate all of their arguments otherwise each specification will override the ones before.</p>
<p>Each option may be unambiguously abbreviated.</p>
<dl> 
<dt><b>--time</b><i> time_expression</i></dt> 
<dd>Execute as though <i>time_expression</i> were the current time. <p><i>Time_expression</i> is processed by <b>Time::Parsedate(3pm)</b> so relative time and date strings are permitted. See <b>Time::Parsedate(3pm)</b> for more details.</p> </dd> 
<dt><b>--tree</b></dt> 
<dd>Only delete the image tree, leave in place the rest of the image directory with summary, log and any other image administrative files.</dd> 
<dt><b>--vault</b><i> vault</i></dt> 
<dd>Restrict expiration to the specified <i>vault</i>.</dd> 
<dt><b>--no-run</b></dt> 
<dd>Don't actually do anything. Just display what would have happened.</dd> 
<dt><b>--quiet</b></dt> 
<dd>Run quietly, only report errors. <p>Normally <b>dirvish-expire</b> will report the images deleted.</p> </dd>
</dl> <h2>EXIT CODES</h2>
<p>To facilitate further automation and integration of <b>dirvish-expire</b> with other tools <b>dirvish-expire</b> provides rationalised exit codes. The exit codes are range based. While the code for a specific error may change from one version to another it will remain within the specified range. So don't test for specific exit codes but instead test for a range of values. To the degree possible higher value ranges indicate more severe errors.</p>
<dl> 
<dt>0</dt> 
<dd>success</dd> 
<dt>200-219</dt> 
<dd>An error was encountered in loading a configuration file.</dd> 
<dt>220-254</dt> 
<dd>An error was detected in the configuration.</dd> 
<dt>255</dt> 
<dd>Incorrect usage.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/etc/dirvish/master.conf</b></dt> 
<dd>alternate master configuration file.</dd> 
<dt><b>/etc/dirvish.conf</b></dt> 
<dd>master configuration file.</dd> 
<dt><i>bank/vault/image/</i><b>summary</b></dt> 
<dd>image creation summary.</dd> 
<dt><i>bank/vault/image/</i><b>tree</b></dt> 
<dd>actual image of source directory tree.</dd>
</dl> <h2>SEE ALSO</h2>
<pre>dirvish.conf(5)
Time::ParseDate(3pm)</pre> <h2>BUGS</h2>
<p><b>Dirvish-expire</b> will walk the file hierarchy of all banks or the specified vault looking for summary files. Anything non-dirvish in there may cause excess file-walking.</p>
