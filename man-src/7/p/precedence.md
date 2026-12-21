---
title: "precedence(7)"
name: "precedence"
section: "7"
letter: "p"
url: "/docs/linux/man/7-precedence/"
description: "operator – C operator precedence and order of evaluation"
---

<p>operator – C operator precedence and order of evaluation</p> <h2>DESCRIPTION</h2>
<p>This manual page lists C operators and their precedence in evaluation.</p>

<table> <tr> <td><b>Operator</b></td> <td><b>Associativity</b></td> <td><b>Notes</b></td> </tr> <tr> <td>() _Generic()</td> <td>-</td> <td>[1]</td> </tr> <tr> <td>[] () . -&gt; ++ -- (type){}</td> <td>left to right</td> <td>[2] [3]</td> </tr> <tr> <td>++ -- &amp; * + - ~ ! _Countof sizeof alignof _Maxof _Minof</td> <td>right to left</td> <td>[4]</td> </tr> <tr> <td>(type)</td> <td>right to left</td> </tr> <tr> <td>* / %</td> <td>left to right</td> </tr> <tr> <td>+ -</td> <td>left to right</td> </tr> <tr> <td>&lt;&lt; &gt;&gt;</td> <td>left to right</td> </tr> <tr> <td>&lt; &gt; &lt;= &gt;=</td> <td>left to right</td> </tr> <tr> <td>== !=</td> <td>left to right</td> </tr> <tr> <td>&amp;</td> <td>left to right</td> </tr> <tr> <td>^</td> <td>left to right</td> </tr> <tr> <td>|</td> <td>left to right</td> </tr> <tr> <td>&amp;&amp;</td> <td>left to right</td> </tr> <tr> <td>||</td> <td>left to right</td> </tr> <tr> <td>?:</td> <td>right to left</td> </tr> <tr> <td>= *= /= %= += -= &lt;&lt;= &gt;&gt;= &amp;= ^= |=</td> <td>right to left</td> </tr> <tr> <td>,</td> <td>left to right</td> </tr>
</table>
<p>The following notes provide further information to the above table:</p>

<dl> 
<dt>[1]</dt> 
<dd>The () at this precedence is the parenthesized expression.</dd> 
<dt>[2]</dt> 
<dd>The () at this precedence is the function call operator.</dd> 
<dt>[3]</dt> 
<dd>The ++ and -- operators at this precedence level are the postfix flavors of the operators.</dd> 
<dt>[4]</dt> 
<dd>The ++ and -- operators at this precedence level are the prefix flavors of the operators.</dd>
</dl>
