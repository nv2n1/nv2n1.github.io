---
title: "Class::Singleton(3)"
name: "class-singleton"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-singleton/"
description: "Class::Singleton – Implementation of a \"Singleton\" class"
---

<p>Class::Singleton – Implementation of a &quot;Singleton&quot; class</p> <h2>SYNOPSIS</h2>
<pre><code>    use Class::Singleton;
    
    my $one = Class::Singleton-&gt;instance();   # returns a new instance
    my $two = Class::Singleton-&gt;instance();   # returns same instance</code></pre><h2>DESCRIPTION</h2>
<p>This is the &quot;Class::Singleton&quot; module. A Singleton describes an object class that can have only one instance in any system. An example of a Singleton might be a print spooler or system registry. This module implements a Singleton class from which other classes can be derived. By itself, the &quot;Class::Singleton&quot; module does very little other than manage the instantiation of a single object. In deriving a class from &quot;Class::Singleton&quot;, your module will inherit the Singleton instantiation method and can implement whatever specific functionality is required.</p>
<p>For a description and discussion of the Singleton class, see &quot;Design Patterns&quot;, Gamma et al, Addison-Wesley, 1995, ISBN 0-201-63361-2.</p> <h3>Using the Class::Singleton Module</h3>
<p>To import and use the &quot;Class::Singleton&quot; module the following line should appear in your Perl program:</p>

<pre>    use Class::Singleton;
</pre>
<p>The <b>instance()</b> method is used to create a new &quot;Class::Singleton&quot; instance, or return a reference to an existing instance. Using this method, it is only possible to have a single instance of the class in any system.</p>

<pre>    my $highlander = Class::Singleton-&gt;instance();
</pre>
<p>Assuming that no &quot;Class::Singleton&quot; object currently exists, this first call to <b>instance()</b> will create a new &quot;Class::Singleton&quot; and return a reference to it. Future invocations of <b>instance()</b> will return the same reference.</p>

<pre>    my $macleod    = Class::Singleton-&gt;instance();
</pre>
<p>In the above example, both $highlander and $macleod contain the same reference to a &quot;Class::Singleton&quot; instance. There can be only one.</p> <h3>Deriving Singleton Classes</h3>
<p>A module class may be derived from &quot;Class::Singleton&quot; and will inherit the <b>instance()</b> method that correctly instantiates only one object.</p>

<pre>    package PrintSpooler;
    use base 'Class::Singleton';
    
    # derived class specific code
    sub submit_job {
        ...
    }
    
    sub cancel_job {
        ...
    }
</pre>
<p>The &quot;PrintSpooler&quot; class defined above could be used as follows:</p>

<pre>    use PrintSpooler;
    
    my $spooler = PrintSpooler-&gt;instance();
    
    $spooler-&gt;submit_job(...);
</pre>
<p>The <b>instance()</b> method calls the <b>_new_instance()</b> constructor method the first and only time a new instance is created. All parameters passed to the <b>instance()</b> method are forwarded to <b>_new_instance()</b>. In the base class the <b>_new_instance()</b> method returns a blessed reference to a hash array containing any arguments passed as either a hash reference or list of named parameters.</p>

<pre>    package MyConfig;
    use base 'Class::Singleton';
    
    sub foo {
        shift-&gt;{ foo };
    }
    
    sub bar {
        shift-&gt;{ bar };
    }
    
    package main;
    
    # either: hash reference of named parameters
    my $config = MyConfig-&gt;instance({ foo =&gt; 10, bar =&gt; 20 });
    
    # or: list of named parameters
    my $config = MyConfig-&gt;instance( foo =&gt; 10, bar =&gt; 20 );
    
    print $config-&gt;foo();   # 10
    print $config-&gt;bar();   # 20
</pre>
<p>Derived classes may redefine the <b>_new_instance()</b> method to provide more specific object initialisation or change the underlying object type (to a list reference, for example).</p>

<pre>    package MyApp::Database;
    use base 'Class::Singleton';
    use DBI;
    
    # this only gets called the first time instance() is called
    sub _new_instance {
        my $class = shift;
        my $self  = bless { }, $class;
        my $db    = shift || &quot;myappdb&quot;;    
        my $host  = shift || &quot;localhost&quot;;
        
        $self-&gt;{ DB } = DBI-&gt;connect(&quot;DBI:mSQL:$db:$host&quot;)
            || die &quot;Cannot connect to database: $DBI::errstr&quot;;
        
        # any other initialisation...
        
        return $self;
    }
</pre>
<p>The above example might be used as follows:</p>

<pre>    use MyApp::Database;
    
    # first use - database gets initialised
    my $database = MyApp::Database-&gt;instance();
</pre>
<p>Some time later on in a module far, far away...</p>

<pre>    package MyApp::FooBar
    use MyApp::Database;
    
    # this FooBar object needs access to the database; the Singleton
    # approach gives a nice wrapper around global variables.
    
    sub new {
        my $class = shift;
        bless {
            database =&gt; MyApp::Database-&gt;instance(),
        }, $class;
    }
</pre>
<p>The &quot;Class::Singleton&quot; <b>instance()</b> method uses a private hash to store a reference to any existing instance of the object, keyed against the derived class package name.</p>
<p>This allows different classes to be derived from &quot;Class::Singleton&quot; that can co-exist in the same system, while still allowing only one instance of any one class to exist. For example, it would be possible to derive both '&quot;PrintSpooler&quot;' and '&quot;MyApp::Database&quot;' from &quot;Class::Singleton&quot; and have a single instance of <i>each</i> in a system, rather than a single instance of <i>either</i>.</p>
<p>You can use the <b>has_instance()</b> method to find out if a particular class already has an instance defined. A reference to the instance is returned or &quot;undef&quot; if none is currently defined.</p>

<pre>    my $instance = MyApp::Database-&gt;has_instance()
        || warn &quot;No instance is defined yet&quot;;
</pre> <h3>Methods</h3>
<dl> 
<dt><b>instance()</b></dt> 
<dd>This method is called to return a current object instance or create a new one by calling <b>_new_instance()</b>.</dd> 
<dt><b>has_instance()</b></dt> 
<dd>This method returns a reference to any existing instance or &quot;undef&quot; if none is defined.  <pre>    my $testing = MySingleton1-&gt;has_instance()
        || warn &quot;No instance defined for MySingleton1&quot;;
    </pre> </dd> 
<dt><b>_new_instance()</b></dt> 
<dd>This &quot;private&quot; method is called by <b>instance()</b> to create a new object instance if one doesn't already exist. It is not intended to be called directly (although there's nothing to stop you from calling it if you're really determined to do so). <p>It creates a blessed hash reference containing any arguments passed to the method as either a hash reference or list of named parameters.</p>  <pre>    # either: hash reference of named parameters
    my $example1 = MySingleton1-&gt;new({ pi =&gt; 3.14, e =&gt; 2.718 });
    # or: list of named parameters
    my $example2 = MySingleton2-&gt;new( pi =&gt; 3.14, e =&gt; 2.718 );
    </pre> <p>It is important to remember that the <b>instance()</b> method will <i>only</i> call the <i></i><b><i>_new_instance()</i></b><i></i> method once, so any arguments you pass may be silently ignored if an instance already exists. You can use the <b>has_instance()</b> method to determine if an instance is already defined.</p> </dd>
</dl> <h2>EXPORTS</h2>
<p><i>None</i>.</p> <h2>KNOWN BUGS</h2>
<p><i>None</i>.</p> <h2>FEEDBACK</h2>
<p>Patches, bug reports, suggestions or any other feedback is welcome.</p>
<p>Patches can be sent as GitHub pull requests at &lt;https://github.com/steve-m-hay/Class-Singleton/pulls&gt;.</p>
<p>Bug reports and suggestions can be made on the CPAN Request Tracker at &lt;https://rt.cpan.org/Public/Bug/Report.html?Queue=Class-Singleton&gt;.</p>
<p>Currently active requests on the CPAN Request Tracker can be viewed at &lt;https://rt.cpan.org/Public/Dist/Display.html?Status=Active;Queue=Class-Singleton&gt;.</p>
<p>Please test this distribution. See CPAN Testers Reports at &lt;https://www.cpantesters.org/&gt; for details of how to get involved.</p>
<p>Previous test results on CPAN Testers Reports can be viewed at &lt;https://www.cpantesters.org/distro/C/Class-Singleton.html&gt;.</p>
<p>Please rate this distribution on CPAN Ratings at &lt;https://cpanratings.perl.org/rate/?distribution=Class-Singleton&gt;.</p> <h2>AVAILABILITY</h2>
<p>The latest version of this module is available from CPAN (see &quot;CPAN&quot; in perlmodlib for details) at</p>
<p>&lt;https://metacpan.org/release/Class-Singleton&gt; or</p>
<p>&lt;https://www.cpan.org/authors/id/S/SH/SHAY/&gt; or</p>
<p>&lt;https://www.cpan.org/modules/by-module/Class/&gt;.</p>
<p>The latest source code is available from GitHub at &lt;https://github.com/steve-m-hay/Class-Singleton&gt;.</p> <h2>INSTALLATION</h2>
<p>See the <i>INSTALL</i> file.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;abw@wardley.org &lt;mailto:abw@wardley.org&gt;&gt; &lt;http://wardley.org/&gt;.</p>
<p>Thanks to Andreas Koenig for providing some significant speedup patches and other ideas.</p>
<p>Steve Hay &lt;shay@cpan.org &lt;mailto:shay@cpan.org&gt;&gt; is now maintaining Class::Singleton as of version 1.5.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1998 Canon Research Centre Europe Ltd.</p>
<p>Copyright (C) 1998-2008 Andy Wardley. All rights reserved.</p>
<p>Copyright (C) 2014, 2020 Steve Hay. All rights reserved.</p> <h2>LICENCE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself, i.e. under the terms of either the GNU General Public License or the Artistic License, as specified in the <i>LICENCE</i> file.</p> <h2>VERSION</h2>
<p>Version 1.6</p> <h2>DATE</h2>
<p>02 Dec 2020</p> <h2>HISTORY</h2>
<p>See the <i>Changes</i> file.</p>
