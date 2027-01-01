---
title: "machineparameters(3)"
name: "machineparameters"
section: "3"
letter: "m"
url: "/docs/linux/man/3-machineparameters/"
description: "math::machineparameters – Compute double precision machine parameters."
---

<p>math::machineparameters – Compute double precision machine parameters.</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require snit</p><p>package require math::machineparameters 0.2</p><p>machineparameters create objectname ?options...?</p><p>objectname configure ?options...?</p><p>objectname cget opt</p><p>objectname destroy</p><p>objectname compute</p><p>objectname get key</p><p>objectname tostring</p><p>objectname print</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <i>math::machineparameters</i> package is the Tcl equivalent of the DLAMCH LAPACK function. In floating point systems, a floating point number is represented by</p> <pre>x = +/- d1 d2 ... dt basis^e
</pre><p>where digits satisfy</p><pre>0 &lt;= di &lt;= basis - 1, i = 1, t
</pre><p>with the convention :</p><ul> <li>t is the size of the mantissa</li> <li>basis is the basis (the &quot;radix&quot;)</li>
</ul>
<p>The <b>compute</b> method computes all machine parameters. Then, the <b>get</b> method can be used to get each parameter. The <b>print</b> method prints a report on standard output.</p> <h2>EXAMPLE</h2>
<p>In the following example, one compute the parameters of a desktop under Linux with the following Tcl 8.4.19 properties :</p> <pre>% parray tcl_platform
tcl_platform(byteOrder) = littleEndian
tcl_platform(machine)   = i686
tcl_platform(os)        = Linux
tcl_platform(osVersion) = 2.6.24-19-generic
tcl_platform(platform)  = unix
tcl_platform(tip,268)   = 1
tcl_platform(tip,280)   = 1
tcl_platform(user)      = &lt;username&gt;
tcl_platform(wordSize)  = 4
</pre><p>The following example creates a machineparameters object, computes the properties and displays it.</p><pre>     set pp [machineparameters create %AUTO%]
     $pp compute
     $pp print
     $pp destroy
</pre><p>This prints out :</p><pre>     Machine parameters
     Epsilon : 1.11022302463e-16
     Beta : 2
     Rounding : proper
     Mantissa : 53
     Maximum exponent : 1024
     Minimum exponent : -1021
     Overflow threshold : 8.98846567431e+307
     Underflow threshold : 2.22507385851e-308
</pre><p>That compares well with the results produced by Lapack 3.1.1 :</p><pre>     Epsilon                      =   1.11022302462515654E-016
     Safe minimum                 =   2.22507385850720138E-308
     Base                         =    2.0000000000000000
     Precision                    =   2.22044604925031308E-016
     Number of digits in mantissa =    53.000000000000000
     Rounding mode                =   1.00000000000000000
     Minimum exponent             =   -1021.0000000000000
     Underflow threshold          =   2.22507385850720138E-308
     Largest exponent             =    1024.0000000000000
     Overflow threshold           =   1.79769313486231571E+308
     Reciprocal of safe minimum   =   4.49423283715578977E+307
</pre><p>The following example creates a machineparameters object, computes the properties and gets the epsilon for the machine.</p><pre>     set pp [machineparameters create %AUTO%]
     $pp compute
     set eps [$pp get -epsilon]
     $pp destroy
</pre> <h2>REFERENCES</h2>
<ul> <li>&quot;Algorithms to Reveal Properties of Floating-Point Arithmetic&quot;, Michael A. Malcolm, Stanford University, Communications of the ACM, Volume 15 , Issue 11 (November 1972), Pages: 949 - 951</li> <li>&quot;More on Algorithms that Reveal Properties of Floating, Point Arithmetic Units&quot;, W. Morven Gentleman, University of Waterloo, Scott B. Marovich, Purdue University, Communications of the ACM, Volume 17 , Issue 5 (May 1974), Pages: 276 - 277</li>
</ul> <h2>CLASS API</h2>
<dl> 
<dt><b>machineparameters</b> create <i>objectname</i> ?<i>options</i>...?</dt> 
<dd>The command creates a new machineparameters object and returns the fully qualified name of the object command as its result.</dd>
</dl> <dl> 
<dt><b>-verbose</b> <i>verbose</i></dt> 
<dd>Set this option to 1 to enable verbose logging. This option is mainly for debug purposes. The default value of <i>verbose</i> is 0.</dd>
</dl> <h2>OBJECT API</h2>
<dl> 
<dt><i>objectname</i> <b>configure</b> ?<i>options</i>...?</dt> 
<dd>The command configure the options of the object <i>objectname</i>. The options are the same as the static method <b>create</b>.</dd> 
<dt><i>objectname</i> <b>cget</b> <i>opt</i></dt> 
<dd>Returns the value of the option which name is <i>opt</i>. The options are the same as the method <b>create</b> and <b>configure</b>.</dd> 
<dt><i>objectname</i> <b>destroy</b></dt> 
<dd>Destroys the object <i>objectname</i>.</dd> 
<dt><i>objectname</i> <b>compute</b></dt> 
<dd>Computes the machine parameters.</dd> 
<dt><i>objectname</i> <b>get</b> <i>key</i></dt> 
<dd>Returns the value corresponding with given key. The following is the list of available keys.</dd>
</dl> <ul> <li>-epsilon : smallest value so that 1+epsilon&gt;1 is false</li> <li>-rounding : The rounding mode used on the machine. The rounding occurs when more than t digits would be required to represent the number. Two modes can be determined with the current system : &quot;chop&quot; means than only t digits are kept, no matter the value of the number &quot;proper&quot; means that another rounding mode is used, be it &quot;round to nearest&quot;, &quot;round up&quot;, &quot;round down&quot;.</li> <li>-basis : the basis of the floating-point representation. The basis is usually 2, i.e. binary representation (for example IEEE 754 machines), but some machines (like HP calculators for example) uses 10, or 16, etc...</li> <li>-mantissa : the number of bits in the mantissa</li> <li>-exponentmax : the largest positive exponent before overflow occurs</li> <li>-exponentmin : the largest negative exponent before (gradual) underflow occurs</li> <li>-vmax : largest positive value before overflow occurs</li> <li>-vmin : largest negative value before (gradual) underflow occurs</li>
</ul> <dl> 
<dt><i>objectname</i> <b>tostring</b></dt> 
<dd>Return a report for machine parameters.</dd> 
<dt><i>objectname</i> <b>print</b></dt> 
<dd>Print machine parameters on standard output.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>math</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2008 Michael Baudin &lt;michael.baudin@sourceforge.net&gt;
</pre>
