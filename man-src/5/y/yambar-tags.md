---
title: "yambar-tags(5)"
name: "yambar-tags"
section: "5"
letter: "y"
url: "/docs/linux/man/5-yambar-tags/"
description: "yambar-tags – configuration file"
---

<p>yambar-tags – configuration file</p> <h2>DESCRIPTION</h2>
<p>Tags are the data carriers; it is through tags that modules expose their information. Each module defines its own set of tags.</p>
<p>The available tag <b>types</b> are:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b>Type</b></td> <td><b>Description</b></td> </tr> <tr> <td>string</td> <td>Value is a string. Rendered as-is by the <i>string</i> particle.</td> </tr> <tr> <td>int</td> <td>Value is an integer. Rendered in base 10 by the <i>string</i> particle.</td> </tr> <tr> <td>bool</td> <td>Value is true or false. Rendered as &quot;true&quot; or &quot;false&quot; by the <i>string</i> particle</td> </tr> <tr> <td>float</td> <td>Value is a float. Rendered in base 10, with two decimal digits by the <i>string</i> particle</td> </tr> <tr> <td>range</td> <td>Value is an integer, with a minimum and maximum value associated with it. By default, the <i>string</i> particle renders the value. The <b>:min</b> or <b>:max</b> suffixes may be added to instead render the minimum or maximum value (<i>&quot;{tag_name:min}&quot;</i>).</td> </tr> <tr> <td>realtime</td> <td>Value is an integer that changes in a predictable manner (in &quot;realtime&quot;). This allows the particle to update itself periodically. Only supported by the <b>yambar-particle-progress-bar</b>(5). Other particles can still render the tag's value. And, the <i>string</i> particle recognizes the <b>:unit</b> suffix, which will be translated to a &quot;s&quot; for a tag with &quot;seconds&quot; resolution, or &quot;ms&quot; for one with &quot;milliseconds&quot; resolution.</td> </tr>
</table>
 <h2>FORMATTING</h2>
<p>A tag may be followed by one or more formatters that alter the tags rendition.</p>
<p>Formatters are added by appending a ':' separated list of formatter names:</p>

<p>&quot;{tag_name:max:hex}&quot;</p>
<p>In the table below, &quot;kind&quot; describes the type of action performed by the formatter:</p>

<ul> <li><b>format</b>: changes the representation of the tag's value</li> <li><b>selector</b>: changes what to render</li>
</ul>
<p>In general, formatters of the same kind cannot be combined; if multiple formatters of the same kind are specified, the last one will be used.</p>

<table border="1" style="border-style: solid;"> <tr> <td><b>Formatter</b></td> <td><b>Kind</b></td> <td><b>Applies to</b></td> <td><b>Description</b></td> </tr> <tr> <td>[0]&lt;number&gt;[.]</td> <td>format</td> <td>Numeric tags (integer and floats)</td> <td>The width reserved to the field. The leading '0' is optional and indicates zero padding, as opposed to space padding. The trailing '.' is also optional</td> </tr> <tr> <td>.&lt;number&gt;</td> <td>format</td> <td>Float tags</td> <td>How many decimals to print</td> </tr> <tr> <td>[0]&lt;N&gt;[.]&lt;M&gt;</td> <td>format</td> <td>N: numeric tags, M: float tags</td> <td>Combined version of the two previous formatters</td> </tr> <tr> <td>hex</td> <td>format</td> <td>All tag types</td> <td>Renders a tag's value in hex</td> </tr> <tr> <td>oct</td> <td>format</td> <td>All tag types</td> <td>Renders a tag's value in octal</td> </tr> <tr> <td>%</td> <td>format</td> <td>Range tags</td> <td>Renders a range tag's value as a percentage value</td> </tr> <tr> <td>kb, mb, gb</td> <td>format</td> <td>All tag types</td> <td>Renders a tag's value (in decimal) divided by 1000, 1000^2 or 1000^3. Note: no unit suffix is appended)</td> </tr> <tr> <td>kib, mib, gib</td> <td>format</td> <td>All tag types</td> <td>Same as <b>kb</b>, <b>mb</b> and <b>gb</b>, but divide by 1024^n instead of 1000^n.</td> </tr> <tr> <td>min</td> <td>selector</td> <td>Range tags</td> <td>Renders a range tag's minimum value</td> </tr> <tr> <td>max</td> <td>selector</td> <td>Range tags</td> <td>Renders a range tag's maximum value</td> </tr> <tr> <td>unit</td> <td>selector</td> <td>Realtime tags</td> <td>Renders a realtime tag's unit (e.g. &quot;s&quot;, or &quot;ms&quot;)</td> </tr>
</table>
 <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>A numeric (float or int) tag with at least 3 digits, zero-padded if necessary:</dd>
</dl>
 <pre>{tag:03}</pre> 
<dl> 
<dt>•</dt> 
<dd>A float tag with 2 decimals:</dd>
</dl>
 <pre>{tag:.2}</pre> 
<dl> 
<dt>•</dt> 
<dd>A &quot;byte count&quot; tag in gigabytes:</dd>
</dl>
 <pre>{tag:gib}GB</pre>
