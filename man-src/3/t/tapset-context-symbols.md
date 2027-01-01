---
title: "tapset::context-symbols(3)"
name: "tapset-context-symbols"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tapset-context-symbols/"
description: "tapset::context-symbols – systemtap context-symbols tapset"
---

<p>tapset::context-symbols – systemtap context-symbols tapset</p>
 <h2>DESCRIPTION</h2><p> Context functions provide additional information about where an event occurred. These functions can provide information such as a backtrace to where the event occurred and the current register values for the processor.</p>

<dl> 
<dt><b>stack</b></dt> 
<dd>Return address at given depth of kernel stack backtrace</dd>
<dd>See <i>function::stack</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>print_stack</b></dt> 
<dd>Print out kernel stack from string</dd>
<dd>See <i>function::print_stack</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>sprint_stack</b></dt> 
<dd>Return stack for kernel addresses from string</dd>
<dd>See <i>function::sprint_stack</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>probefunc</b></dt> 
<dd>Return the probe point's function name, if known</dd>
<dd>See <i>function::probefunc</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>probemod</b></dt> 
<dd>Return the probe point's kernel module name</dd>
<dd>See <i>function::probemod</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>modname</b></dt> 
<dd>Return the kernel module name loaded at the address</dd>
<dd>See <i>function::modname</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>symname</b></dt> 
<dd>Return the kernel symbol associated with the given address</dd>
<dd>See <i>function::symname</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>symdata</b></dt> 
<dd>Return the kernel symbol and module offset for the address</dd>
<dd>See <i>function::symdata</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>print_syms</b></dt> 
<dd>Print out kernel stack from string</dd>
<dd>See <i>function::print_syms</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>sprint_syms</b></dt> 
<dd>Return stack for kernel addresses from string</dd>
<dd>See <i>function::sprint_syms</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>symfileline</b></dt> 
<dd>Return the file name and line number of an address.</dd>
<dd>See <i>function::symfileline</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>usymfile</b></dt> 
<dd>Return the file name of a given address.</dd>
<dd>See <i>function::usymfile</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>usymline</b></dt> 
<dd>Return the line number of an address.</dd>
<dd>See <i>function::usymline</i>(3stap) <br/> for details.  </dd></dl> <h2>SEE ALSO</h2>
<p><i>function::stack</i>(3stap), <i>function::print_stack</i>(3stap), <i>function::sprint_stack</i>(3stap), <i>function::probefunc</i>(3stap), <i>function::probemod</i>(3stap), <i>function::modname</i>(3stap), <i>function::symname</i>(3stap), <i>function::symdata</i>(3stap), <i>function::print_syms</i>(3stap), <i>function::sprint_syms</i>(3stap), <i>function::symfileline</i>(3stap), <i>function::usymfile</i>(3stap), <i>function::usymline</i>(3stap), <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap)</p>
