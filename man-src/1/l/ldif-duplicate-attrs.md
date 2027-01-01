---
title: "ldif-duplicate-attrs(1)"
name: "ldif-duplicate-attrs"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldif-duplicate-attrs/"
description: "ldif-duplicate-attrs – check for multi-value attributes in LDIF file"
---

<p>ldif-duplicate-attrs – check for multi-value attributes in LDIF file</p> <h2>Usage</h2>
<p><b>procalldiff</b> [<b>-C</b>] <b>&lt;</b><i>foo.ldif</i> <b>&gt;</b><i>report.txt</i></p>
<p>Input must not contain linewraps. Do use with</p>
<p>{<b>slapcat</b><b>|</b><b>ldapsearch</b><b>} </b><b>-o ldif-wrap=no</b><b> ...</b></p> <h2>Description</h2>
<p>Reads an LDIF file from standard input and checks for the presence of multivalued attributes of all DNs. Whitelisted attribute names are excluded from the problem report. Outputs a statistic sorted by severity to standard output.</p> <h2>Options</h2>
<dl> 
<dt><b>-C</b></dt> 
<dd>Force color output. Useful when piping into `less -R`. (By default, color is only emitted when stdout is a tty.)</dd>
</dl> <h2>Example output</h2>
<pre>	11	cn=67eoG,ou=Muenchen,o=Deutschland
		uid(3) cn(2) fullName(2) mail(2) sn(2)
	10	cn=Hoff,ou=Muenchen,o=Deutschland
		homeCity(2) homePostalAddress(2) homeZipCode(2) l(2)
		telephoneNumber(2)</pre>
<p>The DN cn=67eoG has had three values for the &quot;uid&quot; attribute, two for &quot;cn&quot;, and so on, for a total badness score of 11. The entire output is sorted by:</p>
<dl> 
<dt>1.</dt> 
<dd>Overall, DNs are sorted by descending score.</dd> 
<dt>2.</dt> 
<dd>For a particular DN, attributes are sorted by descending score.</dd> 
<dt>3.</dt> 
<dd>If two attributes have the same score, sort occurs lexicographically ascending.</dd>
</dl> <h2>See also</h2>
<p><b>hxtools</b>(7)</p>
