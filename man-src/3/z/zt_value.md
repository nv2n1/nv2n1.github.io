---
title: "zt_value(3)"
name: "zt_value"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zt_value/"
description: "zt_value, zt_value_kind – variant type for passing data into claim verifiers"
---

<p><code>zt_value</code>, <code>zt_value_kind</code>, – variant type for passing data into claim verifiers</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zt.h&gt;
typedef struct zt_value { ... } zt_value;</code></pre><table> <tr> <td><b>Type</b></td> <td><b>Entry</b></td> <td><b>Description</b></td> </tr> <tr> <td><var>zt_value_kind</var></td> <td>kind</td> <td>Discriminator for the union</td> </tr> <tr> <td><var>const char *</var></td> <td>source</td> <td>Source code used to compute the value</td> </tr> <tr> <td><var>union { ... }</var></td> <td>as</td> <td>Union containing the actual value</td> </tr> <tr> <td><var>bool</var></td> <td>as.boolean</td> <td>Value when used as ZT_BOOLEAN</td> </tr> <tr> <td><var>int</var></td> <td>as.integer</td> <td>Value when used as ZT_INTEGER</td> </tr> <tr> <td><var>unsigned</var></td> <td>as.unsigned_integer</td> <td>Value when used as ZT_UNSIGNED</td> </tr> <tr> <td><var>int</var></td> <td>as.rune</td> <td>Value when used as ZT_RUNE</td> </tr> <tr> <td><var>const char *</var></td> <td>as.string</td> <td>Value when used as ZT_STRING</td> </tr> <tr> <td><var>const void *</var></td> <td>as.pointer</td> <td>Value when used as ZT_POINTER</td> </tr> <tr> <td><var>intmax_t</var></td> <td>as.intmax</td> <td>Value when used as ZT_INTMAX</td> </tr> <tr> <td><var>uintmax_t</var></td> <td>as.uintmax</td> <td>Value when used as ZT_UINTMAX</td> </tr>
</table><pre><code>typedef enum zt_value_kind { ... } zt_value_kind;</code></pre><table> <tr> <td><b>Kind</b></td> <td><b>Description</b></td> </tr> <tr> <td><var>ZT_NOTHING</var></td> <td>Placeholder for unused values</td> </tr> <tr> <td><var>ZT_BOOLEAN</var></td> <td>zt_value.as.boolean is valid</td> </tr> <tr> <td><var>ZT_INTEGER</var></td> <td>zt_value.as.integer is valid (deprecated)</td> </tr> <tr> <td><var>ZT_UNSIGNED</var></td> <td>zt_value.as.unsigned_integer is valid (deprecated)</td> </tr> <tr> <td><var>ZT_RUNE</var></td> <td>zt_value.as.rune is valid</td> </tr> <tr> <td><var>ZT_STRING</var></td> <td>zt_value.as.string is valid</td> </tr> <tr> <td><var>ZT_POINTER</var></td> <td>zt_value.as.pointer is valid</td> </tr> <tr> <td><var>ZT_INTMAX</var></td> <td>zt_value.as.intmax is valid</td> </tr> <tr> <td><var>ZT_UINTMAX</var></td> <td>zt_value.as.uintmax is valid</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>zt_value</code> is a variant-like type that is used to pass values around libzt internals. It is comprised of the <i>kind</i> enumeration, the <i>as</i> union as well as the <i>source</i> string.</p>
<p><code>zt_value_kind</code> describes type of verification function arguments.</p> <h2>IMPLEMENTATION NOTES</h2>
<p><code>zt_value</code> exists to pass packed values of several types from the test source code, through the <code>zt_claim</code> type and into private verification functions that determine test outcome.</p>
<p>Tests using binary relations encode the operator as an argument of kind <i>ZT_STRING</i>.</p> <h2>BUGS</h2>
<p>On some architectures <code>ZT_INTEGER</code> and <code>ZT_UNSIGNED</code> are too short to handle <code>size_t</code> and <code>ssize_t</code> values correctly. They are now deprecated and automatically promoted to <code>ZT_INTMAX</code> and <code>ZT_UINTMAX</code> respectively.</p> <h2>SEE ALSO</h2>
<p>zt_visit_test_case(3), zt_visit_test_suite(3)</p> <h2>HISTORY</h2>
<p><code>zt_value</code> and <code>zt_value_kind</code> first appeared in libzt 0.1</p>
<p><code>ZT_INTMAX</code>, <code>ZT_UINTMAX</code> and the corresponding union members first appeared in libzt 0.3.</p> <h2>AUTHORS</h2>
<p>Zygmunt Krynicki &lt;<a href="mailto:me@zygoon.pl">me@zygoon.pl</a>&gt;</p>
