---
title: "NetSDS::Class::Abstract(3)"
name: "netsds-class-abstract"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netsds-class-abstract/"
description: "NetSDS::Class::Abstract – superclass for all NetSDS APIs"
---

<p>NetSDS::Class::Abstract – superclass for all NetSDS APIs</p> <h2>SYNOPSIS</h2>
<pre><code>        package MyClass;
        use base 'NetSDS::Class::Abstract';
        __PACKAGE__-&gt;mk_accessors(qw/my_field/);
        sub error_sub {
                my ($self) = @_;
                if (!$self-&gt;my_field) {
                        return $self-&gt;error("No my_field defined");
                }
        }
        1;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;NetSDS::Class::Abstract&quot; is a superclass for all other NetSDS classes, containing the following functionality:</p>
<ul> <li>common class constructor</li> <li>safe modules inclusion</li> <li>class and objects accessors</li> <li>logging</li> <li>error handling;</li>
</ul>
<p>All other class/object APIs should inherit this class to use it's functionality in standard way.</p> <h2>CONSTRUCTOR, INITIALIZATION, APPLICATION</h2>
<dl> 
<dt><b>new(%params)</b> - common constructor</dt> 
<dd>new() method implements common constructor for NetSDS classes. Constructor may be overwriten in inherited classes and usually this happens to implement module specific functionality. <p>Constructor requres parameters as hash that are set as object properties.</p>  <pre>        my $object = NetSDS::SomeClass-&gt;new(
                foo =&gt; 'abc',
                bar =&gt; 'def',
        );
    </pre> </dd> 
<dt><b>mk_class_accessors(@properties)</b> - class properties accessor</dt> 
<dd>See Class::Accessor for details.  <pre>        __PACKAGE__-&gt;mk_class_accessors('foo', 'bar');
    </pre> </dd> 
<dt><b>mk_accessors(@propertire)</b> - object properties accessors</dt> 
<dd>See Class::Accessor::Class for details.  <pre>        $self-&gt;mk_accessors('foo', 'bar');
    </pre> <p>Other &quot;Class::Accessor::Class&quot; methods available as well.</p> </dd> 
<dt><b>use_modules(@modules_list)</b> - load modules on demand</dt> 
<dd>use_modules() provides safe on demand modules loader. It requires list of modules names as parameters <p>Return 1 in case of success or &quot;undef&quot; if faied. Error messages in case of failure are available using errstr() call.</p> <p>Example:</p>  <pre>        # Load modules for daemonization
        if ($daemon_mode) {
                $self-&gt;use_modules(&quot;Proc::Daemon&quot;, &quot;Proc::PID::File&quot;);
        }
    </pre> </dd> 
<dt><b>unbless()</b> - return unblessed object</dt> 
<dd>Return unblessed data structure of object that may be used when some code requires non blessed structures (like JSON serialization). <p>Example:</p>  <pre>        my $var = $obj-&gt;unbless();
    </pre> </dd>
</dl> <h2>LOGGING</h2>
<dl> 
<dt><b>logger()</b> - get/set logging handler</dt> 
<dd>&quot;logger&quot; property is an object that should provide functionality handling log messaging. Usually it's object of NetSDS::Logger class or &quot;undef&quot;. However it may another object implementing non-standard features like sending log to e-mail or to DBMS. <p>Example:</p>  <pre>        # Set logger and send log message
        $obj-&gt;logger(NetSDS::Logger-&gt;new());
        $obj-&gt;log(&quot;info&quot;, &quot;Logger connected&quot;);
    </pre> </dd> 
<dt><b>log($level, </b><b>$message</b><b>)</b> - write log message</dt> 
<dd>Paramters: log level, log message  <pre>        $obj-&gt;log(&quot;info&quot;, &quot;We still alive&quot;);
    </pre> </dd>
</dl> <h2>ERROR HANDLING</h2>
<dl> 
<dt><b>error($msg, [$code])</b> - set error message and code</dt> 
<dd>error() method set error message and optional error code. It can be invoked in both class and object contexts. <p>Example 1: set class error</p>  <pre>        NetSDS::Foo-&gt;error(&quot;Mistake found&quot;);
    </pre> <p>Example 2: set object error with code</p>  <pre>        $obj-&gt;error(&quot;Can't launch rocket&quot;, BUG_STUPID);
    </pre> </dd> 
<dt><b>errstr()</b> - retrieve error message</dt> 
<dd>errstr() method returns error string in both object and class contexts. <p>Example:</p>  <pre>        warn &quot;We have an error: &quot; . $obj-&gt;errstr;
    </pre> </dd> 
<dt><b>errcode()</b> - retrieve error code</dt> 
<dd>errcode() method returns error code in both object and class contexts. <p>Example:</p>  <pre>        if ($obj-&gt;errcode == 42) {
                print &quot;Epic fail! We've found an answer!&quot;;
        }
    </pre> </dd>
</dl> <h2>EXAMPLES</h2>
<p>See &quot;samples&quot; directory and other &quot;NetSDS&quot; moduleis for examples of code.</p> <h2>SEE ALSO</h2>
<p>Class::Accessor::Class</p> <h2>AUTHOR</h2>
<p>Michael Bochkaryov &lt;misha@rattler.kiev.ua&gt;</p> <h2>LICENSE</h2>
<p>Copyright (C) 2008-2009 Net Style Ltd.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA 02111-1307 USA</p>
