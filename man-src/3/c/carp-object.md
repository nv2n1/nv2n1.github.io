---
title: "Carp::Object(3)"
name: "carp-object"
section: "3"
letter: "c"
url: "/docs/linux/man/3-carp-object/"
description: "Carp::Object – a replacement for Carp or Carp::Clan, object-oriented"
---

<p>Carp::Object – a replacement for Carp or Carp::Clan, object-oriented</p> <h2>SYNOPSIS</h2>
<h3>Object-oriented API</h3><pre><code>  use Carp::Object ();
  my $carper = Carp::Object-&gt;new(%options);
  # warn of error (from the perspective of caller)
  $carper-&gt;carp("this is very wrong") if some_bad_condition();
  # die of error (from the perspective of caller)
  $carper-&gt;croak("that's a dead end") if some_deadly_condition();
  
  # warn with full stacktrace
  $carper-&gt;cluck("this is very wrong");
  # die with full stacktrace
  $carper-&gt;confess("that's a dead end");</code></pre><h3>Functional API</h3><pre><code>  use Carp::Object qw/:all/;            # many other import options are available, see below
  our %CARP_OBJECT_CONSTRUCTOR = (...); # optional opportunity to tune the carping behaviour
  our @CARP_NOT = (...);                # optional opportunity to exclude packages from stack traces
  
  # warn of error (from the perspective of caller)
  carp "this is very wrong" if some_bad_condition();
  
  # die of error (from the perspective of caller)
  croak "that's a dead end" if some_deadly_condition();
  # full stacktrace
  cluck "this is very wrong";
  confess "that's a dead end";
  # temporary change some parameters, like for example the "clan" of modules to ignore
  { local %CARP_OBJECT_CONSTRUCTOR = (clan =&gt; qw(^(Foo|Bar)));
     croak "wrong call to Foo-&gt;.. or to Bar-&gt;.." if $something_is_wrong; }</code></pre><h2>DESCRIPTION</h2>
<p>This is an object-oriented alternative to &quot;croak&quot; in Carp or &quot;croak&quot; in Carp::Clan, for reporting errors in modules from the perspective of the caller instead of reporting the internal implementation line where the error occurs.</p>
<p>Carp or Carp::Clan were designed long ago, at a time when Perl had no support yet for object-oriented programming; therefore they only have a functional API that is not very well suited for extensions. The present module attempts to mimic the same behaviour, but with an object-oriented implementation that offers more tuning options, and also supports errors raised as Exception objects.</p>
<p>Unlike Carp or Carp::Clan, where the presentation of stack frames is hard-coded, here it is delegated to Devel::StackTrace. This means that clients can also take advantage of options in Devel::StackTrace to tune the output -- or even replace it by another class.</p>
<p>Clients can choose between the object-oriented API, presented in the next chapter, or a traditional functional API compatible with Carp or Carp::Clan, presented in the following chapter.</p>
<p><b>DISCLAIMER</b>: this module is very young and not battle-proofed yet. Despite many efforts to make it behave as close as possible to the original Carp, there might be some edge cases where it is not strictly equivalent. If you encounter such situations, please open an issue at &lt;https://github.com/damil/Carp-Object/issues&gt;.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  use Carp::Object (); # '()' to avoid importing any symbols
  my $carper = Carp::Object-&gt;new(%options);
</pre>
<p>This is the constructor for a &quot;carper&quot; object. Options are :</p>
<dl> 
<dt>verbose</dt> 
<dd>if true, a 'croak' method call is treated as a 'confess', and a 'carp' is treated as a 'cluck'.</dd> 
<dt>stacktrace_class</dt> 
<dd>The class to be used for inspecting stack traces. Default is Devel::StackTrace.</dd> 
<dt>clan</dt> 
<dd>A regexp for identifying packages that should be skipped in stack traces, like in Carp::Clan. This option internally computes a &quot;frame_filter&quot; and therefore is incompatible with the &quot;frame_filter&quot; option.</dd> 
<dt>display_frame</dt> 
<dd>A reference to a subroutine for computing a textual representation of a stack frame. The default is _default_display_frame, which is a light wrapper on top of &quot;as_string&quot; in Devel::StackTrace::Frame, with improved representation of method calls. The given subroutine will receive three arguments :</dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>a reference to a Devel::StackTrace::Frame instance</dd> 
<dt>2.</dt> 
<dd>a boolean flag telling if this is the first stack frame in the list (because the display algorithm is usually different for the first stack frame).</dd> 
<dt>3.</dt> 
<dd>A hashref of optional parameters. Currently there is only one option &quot;max_arg_length&quot;, discribed in &quot;as_string(\%p)&quot; in Devel::StackTrace.</dd>
</dl> 
<dl> 
<dt>display_frame_param</dt> 
<dd>The optional hashref to be supplied as third parameter to the &quot;display_frame&quot; subroutine.</dd> 
<dt>ignore_class</dt> 
<dd>an arrayref of classes that will be passed to Devel::StackTrace; any class that belongs to or inherits from that list will be ignored in stack traces. &quot;Carp::Object&quot; will automatically add itself to the list supplied by the client.</dd>
</dl>
<p>In addition to these options, the constructor also accepts all options to &quot;new&quot; in Devel::StackTrace, like for example &quot;ignore_package&quot;, &quot;skip_frames&quot;, &quot;frame_filter&quot;, &quot;indent&quot;, etc.</p> <h3>croak</h3>
<p>Die of error, from the perspective of the caller.</p> <h3>carp</h3>
<p>Warn of error, from the perspective of the caller.</p> <h3>confess</h3>
<p>Die of error, with full stack backtrace.</p> <h3>cluck</h3>
<p>Warn of error, with full stack backtrace.</p> <h3>msg</h3>
<pre>  my $msg = $carper-&gt;msg($errstr, $n_frames);
</pre>
<p>Build the message to be used for dieing or warning. $errstr is the initial error message; it may be a plain string or an exception object with a stringification method. $n_frames is the number of stack frames to display (usually 1); if undefined, the whole stack trace is displayed.</p> <h2>FUNCTIONAL API: THE <b>IMPORT()</b> METHOD</h2>
<pre>  use Carp::Object;                # no import list =&gt; defaults to (':carp');
  # or
  use Carp::Object @import_list;
</pre>
<p>When using this functional API, subroutines equivalent to their corresponding object-oriented methods are exported into the caller's symbol table: the caller can then call &quot;carp&quot;, &quot;croak&quot;, etc. like with the venerable Carp module.</p> <h3>Import list</h3>
<p>The import list accepts the following items :</p>
<dl> 
<dt>&quot;carp&quot;, &quot;croak&quot;, &quot;confess&quot; and/or &quot;cluck&quot;</dt> 
<dd>Individual import of specific routines</dd> 
<dt>&quot;:carp&quot;</dt> 
<dd>Import group equivalent to the list &quot;carp&quot;, &quot;croak&quot;, &quot;confess&quot;.</dd> 
<dt>&quot;:all&quot;</dt> 
<dd>Import group equivalent to the list &quot;carp&quot;, &quot;croak&quot;, &quot;confess&quot;, &quot;cluck&quot;.</dd> 
<dt>&quot;\%options&quot;</dt> 
<dd>A hashref within the import list is interpreted as a collection of importing options, in the spirit of Sub::Exporter or Exporter::Tiny. Admitted options are :</dd>
</dl> <dl> 
<dt>&quot;-as&quot;</dt> 
<dd> <pre>  use Carp::Object carp =&gt; {-as =&gt; 'complain'}, croak =&gt; {-as =&gt; 'explode'};
    </pre> <p>Local name for the last imported function.</p> </dd> 
<dt>&quot;-prefix&quot;</dt> 
<dd> <pre>  use Carp::Object qw/carp croak/, {-prefix =&gt; 'CO_'};
  ...
  CO_croak &quot;aargh&quot;;
    </pre> <p>Names of imported functions will be prefixed by this string.</p> </dd> 
<dt>&quot;-suffix&quot;</dt> 
<dd> <pre>  use Carp::Object qw/carp croak/, {-suffix =&gt; '_CO'};
  ...
  croak_CO &quot;ouch&quot;;
    </pre> <p>Names of imported functions will be suffixed by this string.</p> </dd> 
<dt>&quot;-constructor_args&quot;</dt> 
<dd> <pre>  use Carp::Object qw/carp croak/, {-constructor_args =&gt; {indent =&gt; 0}};
    </pre> <p>The given hashref will be passed to &quot;new&quot; in Carp::Object at each call to an imported function.</p> </dd>
</dl> 
<dl> 
<dt>&quot;-reexport&quot;</dt> 
<dd> <pre>  use Carp::Object -reexport =&gt; qw/carp croak/;
    </pre> <p>Imported symbols will be reexported into the caller of the caller ! This is useful when several modules from a same family share a common carping module. See DBIx::DataModel::Carp for an example (actually, this was the initial motivation for working on &quot;Carp::Object&quot;().</p> </dd> 
<dt><i>regexp</i></dt> 
<dd> <pre>  use Carp::Object qw(^(MyClan::|FriendlyOther::));
    </pre> <p>If the import item &quot;looks like a regexp&quot;, it is interpreted as syntactic sugar for &quot;use Carp::Object {-constructor_args =&gt; {clan =&gt; ..}}&quot;, in order to be compatible with the API of Carp::Clan.</p> <p>The import item &quot;looks like a regexp&quot; if it starts with a '^' character, or contains a '|' or a '('.</p> </dd>
</dl> <h3>Global variables</h3>
<p>When using the functional API, customization of &quot;Carp::Object&quot; can be done indirectly through global variables in the calling package. Such variables can be localized in inner blocks if some specific behaviour is needed.</p>
<p><i>%CARP_OBJECT_CONSTRUCTOR</i><i></i></p>

<pre>  { local %CARP_OBJECT_CONSTRUCTOR = (indent =&gt; 0);
    confess &quot;I'm a great sinner&quot;; # for this call, stack frames will not be indented
  }
</pre>
<p>The content of this hash will be passed to &quot;new&quot; in Carp::Object at each call to an imported function.</p>
<p><i>@CARP_NOT</i><i></i></p>
<p>The content of this array will be passed as &quot;ignore_package&quot; argument to to &quot;new&quot; in Carp::Object at each call to an imported function.</p>
<p><i>$Carp::Verbose</i><i></i></p>
<p>if true, a 'croak' method call is treated as a 'confess', and a 'carp' is treated as a 'cluck'.</p> <h2>INTERNAL SUBROUTINES</h2> <h3>_default_display_frame</h3>
<p>This is the internal routine for displaying a stack frame.</p>
<p>It calls &quot;as_string&quot; in Devel::StackTrace::Frame for doing most of the work. An additional feature is that the presentation string is rewritten for frames that &quot;look like a method call&quot; : instead of &quot;Foobar::method('Foobar=...', @other_args)&quot;, we write &quot;Foobar=...-&gt;method(@other_args)&quot;, so that method calls become apparent within the stack trace.</p>
<p>A frame &quot;looks like a method call&quot; if the first argument to the routine is a string identical to the class, or reference blessed into that class.</p> <h2>AUTHOR</h2>
<p>Laurent Dami, &lt;dami at cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2024 by Laurent Dami.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
