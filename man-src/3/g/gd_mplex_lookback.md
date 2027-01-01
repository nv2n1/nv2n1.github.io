---
title: "gd_mplex_lookback(3)"
name: "gd_mplex_lookback"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_mplex_lookback/"
description: "gd_mplex_lookback – set the GetData lookback length for MPLEX fields."
---

<p>gd_mplex_lookback – set the GetData lookback length for MPLEX fields.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
void gd_mplex_lookback(DIRFILE *dirfile, int lookback);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_mplex_lookback</b>() function controls how far GetData searches backwards for the initial value of a field when reading a <b>MPLEX</b> field from the <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) database specified by <i>dirfile</i>.</p>
<p>If the first sample returned of a <b>MPLEX</b> field does not contain the value of the field, because the index field does not take on the specified multiplex index value, GetData must search the field backwards to find the last time the field was updated, in order to propagate that value into the initial portion of the returned data. (See <b>gd_getdata</b>(3) for further discussion on the data returned for a <b>MPLEX</b> field).</p>
<p>This function sets the amount of data GetData searches before giving up according to the value of <i>lookback</i>. If <i>lookback</i> is zero, this search is disabled completely, and the start of the returned data will be padded (with zero or IEEE-754-conformant not-a-number) unless the first sample returned happens to contain the value of the field. If <i>lookback</i> is the special symbol <b>GD_LOOKBACK_ALL</b>, GetData will exhaustively search all available data before the returned portion for an initial value.</p>
<p>If not one of the special values, <i>lookback</i> should be a positive integer specifying the number of <b>MPLEX</b> periods to search. Each <b>MPLEX</b> field has its own period, measured in samples of the index field, which is defined as follows:</p>
<ul> <li>if the <b>MPLEX</b> field in question specifies an optional <i>period</i> positive parameter (see the <b>MPLEX</b> definition in <a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a>(5)), its period is that many samples;</li> <li>otherwise, if the <b>MPLEX</b> field's <i>count_val</i> is at least five, its period is one more sample than twice that value;</li> <li>otherwise, the period is ten samples.</li>
</ul>
<p>So, given the following <b>MPLEX</b> definitions:</p>
<dl> 
 
<dd>field1 <b>MPLEX</b> data_field index_field 7 12 <br/> field2 <b>MPLEX</b> data_field index_field 2 6 <br/> field3 <b>MPLEX</b> data_field index_field 7 <br/> field4 <b>MPLEX</b> data_field index_field 2</dd>
</dl>
<p><i>field1</i> has a period of 12 samples and <i>field2</i> a period of 6 samples (both the value of their <i>period</i> parameters); <i>field3</i> has a period of 15 samples (one more than twice it's <i>count_val</i>), and <i>field4</i> has a period of 10 samples (the default value, since its <i>count_val</i> is less than five).</p>
<p>The initial value of the <b>MPLEX</b> lookback is ten periods. This value is provided in getdata.h as <b>GD_DEFAULT_LOOKBACK</b>.</p>
<p>This function always succeeds and returns no value.</p>
 <h2>HISTORY</h2>
<p>The <b>gd_mplex_lookback</b>() function appeared in GetData-0.8.0.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_getdata</b>(3), <b>gd_open</b>(3), <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5), <a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a>(5)</p>
