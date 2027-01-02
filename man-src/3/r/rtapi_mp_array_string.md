---
title: "RTAPI_MP_ARRAY_STRING(3)"
name: "rtapi_mp_array_string"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtapi_mp_array_string/"
description: "rtapi_module_param – Specifying module parameters"
---

<p>rtapi_module_param – Specifying module parameters</p>
 <h2>SYNTAX</h2>
<p>RTAPI_MP_INT(<i>var</i>, <i>description</i>)</p>

<p>RTAPI_MP_LONG(<i>var</i>, <i>description</i>)</p>

<p>RTAPI_MP_STRING(<i>var</i>, <i>description</i>)</p>

<p>RTAPI_MP_ARRAY_INT(<i>var</i>, <i>num</i>, <i>description</i>)</p>

<p>RTAPI_MP_ARRAY_LONG(<i>var</i>, <i>num</i>, <i>description</i>)</p>

<p>RTAPI_MP_ARRAY_STRING(<i>var</i>, <i>num</i>, <i>description</i>)</p>

<p>MODULE_LICENSE(<i>license</i>)</p>

<p>MODULE_AUTHOR(<i>author</i>)</p>

<p>MODULE_DESCRIPTION(<i>description</i>)</p>

<p>EXPORT_FUNCTION(<i>function</i>)</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt><i>var</i></dt> 
<dd>The variable where the parameter should be stored</dd> 
<dt><i>description</i></dt> 
<dd>A short description of the parameter or module</dd> 
<dt><i>num</i></dt> 
<dd>The maximum number of values for an array parameter</dd> 
<dt><i>license</i></dt> 
<dd>The license of the module, for instance &quot;GPL&quot;</dd> 
<dt><i>author</i></dt> 
<dd>The author of the module</dd> 
<dt><i>function</i></dt> 
<dd>The pointer to the function to be exported  </dd>
</dl> <h2>DESCRIPTION</h2>
<p>These macros are portable ways to declare kernel module parameters. They must be used in the global scope, and are not followed by a terminating semicolon. They must be used after the associated variable or function has been defined.</p>
 <h2>NOTES</h2>
<p>EXPORT_FUNCTION makes a symbol available for use by a subsequently loaded component. It is unrelated to HAL functions, which are described in hal_export_funct(3hal)</p>
 <h2>Interpretation of license strings</h2>
<p><b>MODULE_LICENSE</b> follows the kernel's definition of license strings. Notably, &quot;GPL&quot; indicates &quot;GNU General Public License v2 <i>or later</i>&quot;. (emphasis ours).</p>

<dl> 
<dt><b>&quot;GPL&quot;</b></dt> 
<dd>GNU General Public License v2 or later</dd> 
<dt><b>&quot;GPL v2&quot;</b></dt> 
<dd>GNU General Public License v2</dd> 
<dt><b>&quot;GPL and additional rights&quot;</b></dt> 
<dd>GNU General Public License v2 rights and more</dd> 
<dt><b>&quot;Dual BSD/GPL&quot;</b></dt> 
<dd>GNU General Public License v2 or BSD license choice</dd> 
<dt><b>&quot;Dual MIT/GPL&quot;</b></dt> 
<dd>GNU General Public License v2 or MIT license choice</dd> 
<dt><b>&quot;Dual MPL/GPL&quot;</b></dt> 
<dd>GNU General Public License v2 or Mozilla license choice</dd> 
<dt><b>&quot;Proprietary&quot;</b></dt> 
<dd>Non-free products</dd>
</dl>
<p>It is still good practice to include a license block which indicates the author, copyright date, and disclaimer of warranty as recommended by the GNU GPL.</p>
 <h2>REALTIME CONSIDERATIONS</h2>
<p>Not available in userspace code.</p>
