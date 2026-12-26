---
title: "rlm_expr(5)"
name: "rlm_expr"
section: "5"
letter: "r"
url: "/docs/linux/man/5-rlm_expr/"
description: "rlm_expr – FreeRADIUS Module"
---

<p>rlm_expr – FreeRADIUS Module</p> <h2>DESCRIPTION</h2>
<p>The <i>rlm_expr</i> module allows the server to perform limited mathematical calculations. This module is not called directly in any section, it is invoked through the dynamic expansion of strings.</p>
<p>For example, some NAS boxes send a NAS-Port attribute which is a 32-bit number composed of port, card, and interface, all in different bytes. To see these attributes split into pieces, you can have an entry in the 'users' file like:</p>
 <pre>DEFAULT
    Vendor-Interface = `%{expr: %{NAS-Port} / (256 * 256)}`,
    Vendor-Card = `%{expr: (%{NAS-Port} / 256) %% 256}`,
    Vendor-Port = `%{expr: %{NAS-Port} %% 256}`
</pre> <p>where the attributes Vendor-Interface, Vendor-Card, and Vendor-Port are attributes created by either you or a vendor-supplied dictionary.</p>
<p>The mathematical operators supported by the expression module are:</p>
<dl> 
<dt><b>+</b></dt> 
<dd>addition</dd> 
<dt><b>-</b></dt> 
<dd>subtraction</dd> 
<dt><b>/</b></dt> 
<dd>division</dd> 
<dt><b>%%</b></dt> 
<dd>modulo remainder</dd> 
<dt><b>*</b></dt> 
<dd>multiplication</dd> 
<dt><b>&amp;</b></dt> 
<dd>boolean AND</dd> 
<dt><b>|</b></dt> 
<dd>boolean OR</dd> 
<dt><b>()</b></dt> 
<dd>grouping of sub-expressions</dd>
</dl>
<p>NOTE: The modulo remainder operator is '%%', and not '%'. This is due to the '%' character being used as a special character for dynamic translation.</p>
<p>NOTE: These operators do NOT have precedence. The parsing of the input string, and the calculation of the answer, is done strictly left to right. If you wish to order the expressions, you MUST group them into sub-expression, as shown in the previous example.</p>
<p>All of the calculations are performed as unsigned 32-bit integers. <br/>
</p>
 <h2>CONFIGURATION</h2> <pre>modules {
  ...
  expr {
  }
  ...
}
 ...
instantiate {
  ...
  expr
  ...
}</pre> <h2>SECTIONS</h2>
<p><b>instantiate</b></p> <h2>FILES</h2>
<p><i>/etc/freeradius/3.0/radiusd.conf</i></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-radiusd/">radiusd</a></b>(8), <b><a href="/docs/linux/man/5-radiusd-conf/">radiusd.conf</a></b>(5)</p> <h2>AUTHOR</h2>
<p>Chris Parker, cparker@segv.org</p>
