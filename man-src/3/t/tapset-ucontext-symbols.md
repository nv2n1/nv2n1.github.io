---
title: "tapset::ucontext-symbols(3)"
name: "tapset-ucontext-symbols"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tapset-ucontext-symbols/"
description: "tapset::ucontext-symbols – systemtap ucontext-symbols tapset"
---

<p>tapset::ucontext-symbols – systemtap ucontext-symbols tapset</p>
 <h2>DESCRIPTION</h2><p> User context symbol functions provide additional information about <br/> addresses from an application. These functions can provide <br/> information about the user space map (library) that the event occurred or <br/> the function symbol of an address.</p>

<dl> 
<dt><b>ustack</b></dt> 
<dd>Return address at given depth of user stack backtrace</dd>
<dd>See <i>function::ustack</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>usymname</b></dt> 
<dd>Return the symbol of an address in the current task.</dd>
<dd>See <i>function::usymname</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>usymdata</b></dt> 
<dd>Return the symbol and module offset of an address.</dd>
<dd>See <i>function::usymdata</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>print_ustack</b></dt> 
<dd>Print out stack for the current task from string.</dd>
<dd>See <i>function::print_ustack</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>print_usyms</b></dt> 
<dd>Print out user stack from string</dd>
<dd>See <i>function::print_usyms</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>sprint_ustack</b></dt> 
<dd>Return stack for the current task from string.</dd>
<dd>See <i>function::sprint_ustack</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>sprint_usyms</b></dt> 
<dd>Return stack for user addresses from string</dd>
<dd>See <i>function::sprint_usyms</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>usymfileline</b></dt> 
<dd>Return the file name and line number of an address.</dd>
<dd>See <i>function::usymfileline</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>usymfile</b></dt> 
<dd>Return the file name of a given address.</dd>
<dd>See <i>function::usymfile</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>usymline</b></dt> 
<dd>Return the line number of an address.</dd>
<dd>See <i>function::usymline</i>(3stap) <br/> for details.  </dd></dl> <h2>SEE ALSO</h2>
<p><i>function::ustack</i>(3stap), <i>function::usymname</i>(3stap), <i>function::usymdata</i>(3stap), <i>function::print_ustack</i>(3stap), <i>function::print_usyms</i>(3stap), <i>function::sprint_ustack</i>(3stap), <i>function::sprint_usyms</i>(3stap), <i>function::usymfileline</i>(3stap), <i>function::usymfile</i>(3stap), <i>function::usymline</i>(3stap), <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap)</p>
