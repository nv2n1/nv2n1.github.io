---
title: "nncheck(1)"
name: "nncheck"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nncheck/"
description: "nncheck – check for unread articles"
---

<p>nncheck – check for unread articles</p> <h2>SYNOPSIS</h2>
<pre><code>nncheck [ -Q -r -t ] [ -f format ]</code></pre><h2>DESCRIPTION</h2>
<p><i>nncheck</i> will report if there are some articles on the system which you have not read.</p>
<p>Without options, <i>nncheck</i> will simply print a message reporting the number of unread articles with the following format: <br/> There are 327 unread articles in 25 groups <br/> and when there are no unread articles, the following message will be printed: <br/> No News (is good news)</p>
<p><i>nncheck</i> will exit with a value of 0 if there are unread articles, and 99 if there is no news (see the exception for the -r option.)</p>
<p>It is important to notice that even though unread articles have been reported by <i>nncheck</i>, the actual number of unread articles may be much lower (or even zero) when <i>nn</i> is invoked to read the articles. This is because the calculation of the number of unread articles is only based on recorded article number intervals. Invoking <i>nn</i> to read the articles may reveal that the articles have previously been read in another news group, have been expired, or are <i>killed</i> using the <i>auto-kill</i> facility.</p>
<p>The following options are used to modify the amount and format of the output from <i>nncheck</i>:</p>
<dl> 
<dt><b>-Q</b></dt> 
<dd>Quiet operation. No output is produced, only the exit status indicate whether there is unread news.</dd> 
<dt><b>-t</b></dt> 
<dd>Print the name of each group with unread articles, and how many unread articles there are (not counting split digests!).</dd> 
<dt><b>-r</b></dt> 
<dd>Output a single integer value specifying the number of unread articles, and exit with a 0 status (somebody told me this would be useful).</dd> 
<dt>-<b>f</b> <i>format</i></dt> 
<dd>Output the number of unread articles using the specified format. The format is a text that may contain the following %-escapes:  <pre>	<b>%-code</b>	<b>resulting output</b>

	%u	&quot;<i>uuu</i> unread articles&quot;
	%g	&quot;<i>ggg</i> groups&quot;
	%i	&quot;is&quot; if 1 unread article, else &quot;are&quot;
	%U	&quot;<i>uuu</i>&quot;
	%G	&quot;<i>ggg</i>&quot;</pre> <p>where <i>uuu</i> is the number of unread articles, and <i>ggg</i> is the number of groups with unread articles.</p> <p>For example, the default output format is <br/> &quot;There %i %u in %g&quot; <br/> which I prefer to the following less perfect format: <br/> &quot;There are %U unread article(s) in %G group(s)&quot;</p> </dd>
</dl> <h2>FILES</h2>
<p>~/.newsrc	The record of read articles <br/> $db/MASTER	The database master index</p> <h2>SEE ALSO</h2>
<p>nn(1), nngoback(1), nngrab(1), nngrep(1), nnpost(1), nntidy(1) <br/> nnadmin(1M), nnusage(1M), nnmaster(1M)</p> <h2>AUTHOR</h2>
<p>Kim F. Storm, Texas Instruments A/S, Denmark <br/> E-mail: storm@texas.dk</p>
