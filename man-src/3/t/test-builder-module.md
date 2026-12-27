---
title: "Test::Builder::Module(3)"
name: "test-builder-module"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-builder-module/"
description: "Test::Builder::Module – Base class for test modules"
---

<p>Test::Builder::Module – Base class for test modules</p> <h2>SYNOPSIS</h2>
<pre><code>  # Emulates Test::Simple
  package Your::Module;
  my $CLASS = __PACKAGE__;
  use parent 'Test::Builder::Module';
  @EXPORT = qw(ok);
  sub ok ($;$) {
      my $tb = $CLASS-&gt;builder;
      return $tb-&gt;ok(@_);
  }
  
  1;</code></pre><h2>DESCRIPTION</h2>
<p>This is a superclass for Test::Builder-based modules. It provides a handful of common functionality and a method of getting at the underlying Test::Builder object.</p> <h3>Importing</h3>
<p>Test::Builder::Module is a subclass of Exporter which means your module is also a subclass of Exporter. @EXPORT, @EXPORT_OK, etc... all act normally.</p>
<p>A few methods are provided to do the &quot;use Your::Module tests =&gt; 23&quot; part for you.</p>
<p><i>import</i></p>
<p>Test::Builder::Module provides an import() method which acts in the same basic way as Test::More's, setting the plan and controlling exporting of functions and variables. This allows your module to set the plan independent of Test::More.</p>
<p>All arguments passed to import() are passed onto &quot;Your::Module-&gt;builder-&gt;plan()&quot; with the exception of &quot;import =&gt;[qw(things to import)]&quot;.</p>

<pre>    use Your::Module import =&gt; [qw(this that)], tests =&gt; 23;
</pre>
<p>says to import the functions this() and that() as well as set the plan to be 23 tests.</p>
<p>import() also sets the exported_to() attribute of your builder to be the caller of the import() function.</p>
<p>Additional behaviors can be added to your import() method by overriding import_extra().</p>
<p><i>import_extra</i></p>

<pre>    Your::Module-&gt;import_extra(\@import_args);
</pre>
<p>import_extra() is called by import(). It provides an opportunity for you to add behaviors to your module based on its import list.</p>
<p>Any extra arguments which shouldn't be passed on to plan() should be stripped off by this method.</p>
<p>See Test::More for an example of its use.</p>
<p><b>NOTE</b> This mechanism is <i>VERY ALPHA AND LIKELY TO CHANGE</i> as it feels like a bit of an ugly hack in its current form.</p> <h3>Builder</h3>
<p>Test::Builder::Module provides some methods of getting at the underlying Test::Builder object.</p>
<p><i>builder</i></p>

<pre>  my $builder = Your::Class-&gt;builder;
</pre>
<p>This method returns the Test::Builder object associated with Your::Class. It is not a constructor so you can call it as often as you like.</p>
<p>This is the preferred way to get the Test::Builder object. You should <i>not</i> get it via &quot;Test::Builder-&gt;new&quot; as was previously recommended.</p>
<p>The object returned by builder() may change at runtime so you should call builder() inside each function rather than store it in a global.</p>

<pre>  sub ok {
      my $builder = Your::Class-&gt;builder;
      return $builder-&gt;ok(@_);
  }
</pre> <h2>SEE ALSO</h2>
<p>Test2::Manual::Tooling::TestBuilder describes the improved options for writing testing modules provided by Test2.</p>
