---
title: "apertium-pretransfer(1)"
name: "apertium-pretransfer"
section: "1"
letter: "a"
url: "/docs/linux/man/1-apertium-pretransfer/"
description: "apertium-pretransfer – multiword modifier for Apertium"
---

<p><code>apertium-pretransfer</code> – multiword modifier for Apertium</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>apertium-pretransfer</code></td> <td>[<var>input_file</var> [<var>output_file</var>]]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>apertium-pretransfer</code> module applies some changes to multiwords (such as moving the lemma queue of a multiword with inner inflection just after the lemma head). If the input is not a multiword, it does not affect the output.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-n</code>, <code>--no-surface-forms</code></dt> 
<dd>assume no surface forms</dd> 
<dt><code>-e</code>, <code>--compounds</code></dt> 
<dd>treat ~ as compound separator</dd> 
<dt><code>-z</code>, <code>--null-flush</code></dt> 
<dd>null-flushing output on</dd> 
<dt><code>-h</code>, <code>--help</code></dt> 
<dd>Display this help.</dd>
</dl> <h2>EXAMPLES</h2>
<p>You could write the following to show how the expression “trobant-lo a faltar” is analysed:</p> <pre>echo &quot;trobant-lo a faltar&quot; | apertium-destxt | lt-proc ca-es.automorf.bin \
    |./ca-es.tagger --tagger ca-es | apertium-pretransfer</pre> <h2>SEE ALSO</h2>
<p>apertium(1), apertium-destxt(1), apertium-transfer(1), lt-proc(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2005, 2006 Universitat d'Alacant / Universidad de Alicante. This is free software. You may redistribute copies of it under the terms of <a href="https://www.gnu.org/licenses/gpl.html">the GNU General Public License</a>.</p> <h2>BUGS</h2>
<p>Many... lurking in the dark and waiting for you!</p>
