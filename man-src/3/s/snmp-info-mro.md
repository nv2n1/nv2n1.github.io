---
title: "SNMP::Info::MRO(3)"
name: "snmp-info-mro"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-mro/"
description: "SNMP::Info::MRO – Method resolution introspection for SNMP::Info"
---

<p>SNMP::Info::MRO – Method resolution introspection for SNMP::Info</p> <h2>SYNOPSIS</h2>
<pre><code> use SNMP::Info::MRO;
 use Data::Printer;
 # SNMP::Info::MRO::print_* functions
 SNMP::Info::MRO::print_superclasses ('SNMP::Info::Layer3::Juniper');
 # print output using Data::Printer for other functions
 my $buff = SNMP::Info::MRO::all_methods('SNMP::Info::Layer3::Juniper');
 p $buff;</code></pre><h2>DESCRIPTION</h2>
<p>This is a set of helpers to show where a given method in SNMP::Info has been implemented, and which implementation is being used at runtime.</p>
<p>The following distributions are <i>required</i> to run this code:</p>
<ul> <li>PPI</li> <li>Class::ISA</li> <li>Module::Info</li> <li>Module::Load</li>
</ul> <h2>FUNCTIONS</h2>
<p>None of the functions are exported. For all helper functions, you can pass either the name of a Perl module, or an object instance of SNMP::Info.</p>
<dl> 
<dt>all_methods( $module )</dt> 
<dd>Returns the location of methods defined in $module and all its ancestor classes (superclasses), either as Perl subroutines or via %GLOBALS or %FUNCS configuration. The data structure looks like:  <pre> {
   method_name =&gt; {
     globals =&gt; [
       [ Package::Name        =&gt; 'mib_leaf.0' ],
       [ Other::Package::Name =&gt; '1.3.6.1.4.1.9.2.1.58.0' ],
     ],
   },
   other_method_name =&gt; [
     subs =&gt; [
       'Package::Name',
     ],
     funcs =&gt; [
       [ Package::Name =&gt; 'mib_leaf_name' ],
     ],
   ],
 }
    </pre> <p>It should be noted that the order of method resolution in SNMP::Info is to first look for a defined subroutine (this is done by Perl), then the AUTOLOAD sequence will search for a definition in %GLOBALS followed by %FUNCS.</p> <p>The defining class or module at runtime is always the first entry in the list, if it exists:</p>  <pre> $data-&gt;{method_name}-&gt;{subs}-&gt;[0]
   if exists $data-&gt;{method_name}-&gt;{subs};
    </pre> </dd> 
<dt>subroutines( $module )</dt> 
<dd>Returns the set of subroutines defined in $module and all its ancestor classes (superclasses). The data structure looks like:  <pre> {
   method_name =&gt; [
     'Package::Name',
     'Other::Package::Name',
   ],
   other_method_name =&gt; [
     'Package::Name',
   ],
 }
    </pre> <p>Should a subroutine have been defined more than once, the defining classes are listed in reverse order, such that the definition used at runtime is always:</p>  <pre> $data-&gt;{method_name}-&gt;[0];
    </pre> </dd> 
<dt>globals( $module || $object )</dt> 
<dd>Returns a data structure showing how SNMP::Info will resolve MIB Leaf Nodes configured through the %GLOBALS hashes in $module. <p>The data structure looks like:</p>  <pre> {
   method_name =&gt; [
     [ Package::Name        =&gt; 'mib_leaf_name' ],
     [ Other::Package::Name =&gt; '1.3.6.1.4.1.9.2.1.58.0' ],
   ],
   other_method_name =&gt; [
     [ Package::Name =&gt; 'mib_leaf.0' ],
   ],
 }
    </pre> <p>Where a method has been defined in different packages, then they are listed in reverse order, such that the mapping used by SNMP::Info is always:</p>  <pre> $data-&gt;{method_name}-&gt;[0];
    </pre> </dd> 
<dt>funcs( $module || $object )</dt> 
<dd>Returns a data structure showing how SNMP::Info will resolve MIB Tables configured through the %FUNCS hashes in $module. <p>See &quot;GLOBALS&quot; in SNMP::Info::Layer3 for further detail.</p> </dd> 
<dt>munge( $module || $object )</dt> 
<dd>Returns a data structure showing the subroutines used for munging returned values for any method defined in %FUNCS or %GLOBALS. <p>The data structure looks like:</p>  <pre> {
   method_name =&gt; [
     [ Package::Name        =&gt; '&amp;subroutine' ],
     [ Other::Package::Name =&gt; '&amp;Other::Package::subroutine' ],
   ],
   other_method_name =&gt; [
     [ Package::Name =&gt; '&amp;subroutine' ],
   ],
 }
    </pre> <p>Where a mapping has been defined in different packages, then they are listed in reverse order, such that the munge subroutine used by SNMP::Info is always:</p>  <pre> $data-&gt;{method_name}-&gt;[0];
    </pre> </dd> 
<dt>file( $module )</dt> 
<dd>Returns the filename from which Perl will load the given module.</dd> 
<dt>superclasses( $class || $object )</dt> 
<dd>Returns the list (in order) of the names of classes Perl will search to find methods for this SNMP::Info class or object instance. <p>Note this <b>requires</b> the Class::ISA distribution to be installed.</p> </dd> 
<dt>print_globals( $module || $object )</dt> 
<dd>Pretty print the output of globals().</dd> 
<dt>print_funcs( $module || $object )</dt> 
<dd>Pretty print the output of funcs().</dd> 
<dt>print_munge( $module || $object )</dt> 
<dd>Pretty print the output of munge().</dd> 
<dt>print_superclasses( $class || $object )</dt> 
<dd>Pretty print the output of superclasses().</dd>
</dl> <h2>AUTHOR</h2>
<p>Oliver Gorwits &lt;oliver@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by The SNMP::Info Project.</p>

<pre> # Redistribution and use in source and binary forms, with or without
 # modification, are permitted provided that the following conditions are met:
 #
 #    * Redistributions of source code must retain the above copyright notice,
 #      this list of conditions and the following disclaimer.
 #    * Redistributions in binary form must reproduce the above copyright
 #      notice, this list of conditions and the following disclaimer in the
 #      documentation and/or other materials provided with the distribution.
 #    * Neither the name of the University of California, Santa Cruz nor the
 #      names of its contributors may be used to endorse or promote products
 #      derived from this software without specific prior written permission.
 #
 # THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS &quot;AS IS&quot;
 # AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
 # IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE
 # ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT OWNER OR CONTRIBUTORS BE
 # LIABLE FOR # ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR
 # CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF
 # SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS
 # INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN
 # CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE)
 # ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE
 # POSSIBILITY OF SUCH DAMAGE.
</pre>
