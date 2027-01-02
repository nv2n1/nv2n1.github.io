---
title: "Tickit(3)"
name: "tickit"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit/"
description: "\"Tickit\" – Terminal Interface Construction KIT"
---

<p>&quot;Tickit&quot; – Terminal Interface Construction KIT</p> <h2>SYNOPSIS</h2>
<pre><code>   use Tickit;
   use Tickit::Widget::Box;
   use Tickit::Widget::Static;
   my $box = Tickit::Widget::Box-&gt;new(
      h_border =&gt; 4,
      v_border =&gt; 2,
      bg       =&gt; "green",
      child    =&gt; Tickit::Widget::Static-&gt;new(
         text     =&gt; "Hello, world!",
         bg       =&gt; "black",
         align    =&gt; "centre",
         valign   =&gt; "middle",
      ),
   );
   Tickit-&gt;new( root =&gt; $box )-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Tickit&quot; is a high-level toolkit for creating full-screen terminal-based interactive programs. It allows programs to be written in an abstracted way, working with a tree of widget objects, to represent the layout of the interface and implement its behaviours.</p>
<p>Its supported terminal features includes a rich set of rendering attributes (bold, underline, italic, 256-colours, etc), support for mouse including wheel and position events above the 224th column and arbitrary modified key input via <i>libtermkey</i> (all of these will require a supporting terminal as well). It also supports having multiple instances and non-blocking or asynchronous control.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $tickit = Tickit-&gt;new( %args )
</pre>
<p>Constructs a new &quot;Tickit&quot; framework container object.</p>
<p>Takes the following named arguments at construction time:</p>
<dl> 
<dt>term_in =&gt; IO</dt> 
<dd>IO handle for terminal input. Will default to &quot;STDIN&quot;.</dd> 
<dt>term_out =&gt; IO</dt> 
<dd>IO handle for terminal output. Will default to &quot;STDOUT&quot;.</dd> 
<dt>UTF8 =&gt; BOOL</dt> 
<dd>If defined, overrides locale detection to enable or disable UTF-8 mode. If not defined then this will be detected from the locale by using Perl's &quot;${^UTF8LOCALE}&quot; variable.</dd> 
<dt>root =&gt; Tickit::Widget</dt> 
<dd>If defined, sets the root widget using &quot;set_root_widget&quot; to the one specified.</dd> 
<dt>use_altscreen =&gt; BOOL</dt> 
<dd>If defined but false, disables the use of altscreen, even if supported by the terminal. This will mean that the screen contents are stll available after the program has finished.</dd>
</dl> <h2>METHODS</h2> <h3>watch_io</h3>
<pre>   $id = $tickit-&gt;watch_io( $fh, $cond, $code )
</pre>
<p><i>Since version 0.71.</i></p>
<p>Runs the given CODE reference at some point in the future, when IO operations are possible on the given filehandle. $cond should be a bitmask of at least one of the &quot;IO_IN&quot;, &quot;IO_OUT&quot; or &quot;IO_HUP&quot; constants describing which kinds of IO operation the callback is interested in.</p>
<p>Returns an opaque integer value that may be passed to &quot;watch_cancel&quot;. This value is safe to ignore if not required.</p>
<p>When invoked, the callback will receive an event parameter which will be an instances of a type with a field called &quot;cond&quot;. This will contain the kinds of IO operation that are currently possible.</p>

<pre>   $code-&gt;( $info )
   $current_cond = $info-&gt;cond;
</pre>
<p>For example, to watch for both input and hangup conditions and respond to each individually:</p>

<pre>   $tickit-&gt;watch_io( $fh, Tickit::IO_IN|Tickit::IO_HUP,
      sub {
         my ( $info ) = @_;
         if( $info-&gt;cond &amp; Tickit::IO_IN ) {
            ...
         }
         if( $info-&gt;cond &amp; Tickit::IO_HUP ) {
            ...
         }
      }
   );
</pre> <h3>watch_later</h3>
<pre>   $id = $tickit-&gt;watch_later( $code )
</pre>
<p><i>Since version 0.70.</i></p>
<p>Runs the given CODE reference at some time soon in the future. It will not be invoked yet, but will be invoked at some point before the next round of input events are processed.</p>
<p>Returns an opaque integer value that may be passed to &quot;watch_cancel&quot;. This value is safe to ignore if not required.</p> <h3>later</h3>
<pre>   $tickit-&gt;later( $code )
</pre>
<p>For back-compatibility this method is a synonym for &quot;watch_later&quot;.</p> <h3>watch_timer_at</h3>
<pre>   $id = $tickit-&gt;watch_timer_at( $epoch, $code )
</pre>
<p><i>Since version 0.70.</i></p>
<p>Runs the given CODE reference at the given absolute time expressed as an epoch number. Fractions are supported to a resolution of microseconds.</p>
<p>Returns an opaque integer value that may be passed to &quot;watch_cancel&quot;. This value is safe to ignore if not required.</p> <h3>watch_timer_after</h3>
<pre>   $id = $tickit-&gt;watch_timer_after( $delay, $code )
</pre>
<p><i>Since version 0.70.</i></p>
<p>Runs the given CODE reference at the given relative time expressed as a number of seconds hence. Fractions are supported to a resolution of microseconds.</p>
<p>Returns an opaque integer value that may be passed to &quot;watch_cancel&quot;. This value is safe to ignore if not required.</p> <h3>timer</h3>
<pre>   $id = $tickit-&gt;timer( at =&gt; $epoch, $code )
   $id = $tickit-&gt;timer( after =&gt; $delay, $code )
</pre>
<p>For back-compatibility this method is a wrapper for either &quot;watch_timer_at&quot; or &quot;watch_timer_after&quot; depending on the first argument.</p>
<p>Returns an opaque integer value that may be passed to &quot;cancel_timer&quot;. This value is safe to ignore if not required.</p> <h3>watch_signal</h3>
<pre>   $id = $tickit-&gt;watch_signal( $signum, $code )
</pre>
<p><i>Since version 0.72.</i></p>
<p>Runs the given CODE reference whenever the given POSIX signal is received. Signals are given by number, not name.</p>
<p>Returns an opaque integer value that may be passed to &quot;watch_cancel&quot;. This value is safe to ignore if not required.</p> <h3>watch_process</h3>
<pre>   $id = $tickit-&gt;watch_process( $pid, $code )
</pre>
<p><i>Since version 0.72.</i></p>
<p>Runs the given CODE reference when the given child process terminates.</p>
<p>Returns an opaque integer value that may be passed to &quot;watch_cancel&quot;. This value is safe to ignore if not required.</p>
<p>When invoked, the callback will receive an event parameter which will be an instance of a type with a field called &quot;wstatus&quot;. This will contain the exit status of the terminated child process.</p>

<pre>   $code-&gt;( $info )
   $pid    = $info-&gt;pid;
   $status = $info-&gt;wstatus;
</pre> <h3>watch_cancel</h3>
<pre>   $tickit-&gt;watch_cancel( $id )
</pre>
<p><i>Since version 0.70.</i></p>
<p>Removes an idle or timer watch previously installed by one of the other &quot;watch_*&quot; methods. After doing so the code will no longer be invoked.</p> <h3>cancel_timer</h3>
<pre>   $tickit-&gt;cancel_timer( $id )
</pre>
<p>For back-compatibility this method is a synonym for &quot;watch_cancel&quot;.</p> <h3>term</h3>
<pre>   $term = $tickit-&gt;term
</pre>
<p>Returns the underlying Tickit::Term object.</p> <h3>cols</h3> <h3>lines</h3>
<pre>   $cols = $tickit-&gt;cols
   $lines = $tickit-&gt;lines
</pre>
<p>Query the current size of the terminal. Will be cached and updated on receipt of &quot;SIGWINCH&quot; signals.</p> <h3>bind_key</h3>
<pre>   $tickit-&gt;bind_key( $key, $code )
</pre>
<p>Installs a callback to invoke if the given key is pressed, overwriting any previous callback for the same key. The code block is invoked as</p>

<pre>   $code-&gt;( $tickit, $key )
</pre>
<p>If $code is missing or &quot;undef&quot;, any existing callback is removed.</p>
<p>As a convenience for the common application use case, the &quot;Ctrl-C&quot; key is bound to the &quot;stop&quot; method.</p>
<p>To remove this binding, simply bind another callback, or remove the binding entirely by setting &quot;undef&quot;.</p> <h3>rootwin</h3>
<pre>   $tickit-&gt;rootwin
</pre>
<p>Returns the root Tickit::Window.</p> <h3>set_root_widget</h3>
<pre>   $tickit-&gt;set_root_widget( $widget )
</pre>
<p>Sets the root widget for the application's display. This must be a subclass of Tickit::Widget.</p> <h3>tick</h3>
<pre>   $tickit-&gt;tick( $flags )
</pre>
<p>Run a single round of IO events. Does not call &quot;setup_term&quot; or &quot;teardown_term&quot;.</p>
<p>$flags may optionally be a bitmask of the following exported constants:</p>
<dl> 
<dt>RUN_NOHANG</dt> 
<dd>Does not block waiting for IO; simply process whatever is available then return immediately.</dd> 
<dt>RUN_NOSETUP</dt> 
<dd>Do not perform initial terminal setup before waiting on IO events.</dd>
</dl> <h3>run</h3>
<pre>   $tickit-&gt;run
</pre>
<p>Calls the &quot;setup_term&quot; method, then processes IO events until stopped, by the &quot;stop&quot; method, &quot;SIGINT&quot;, &quot;SIGTERM&quot; or the &quot;Ctrl-C&quot; key. Then runs the &quot;teardown_term&quot; method, and returns.</p> <h3>stop</h3>
<pre>   $tickit-&gt;stop
</pre>
<p>Causes a currently-running &quot;run&quot; method to stop processing events and return.</p> <h2>MISCELLANEOUS FUNCTIONS</h2> <h3>version_major</h3> <h3>version_minor</h3> <h3>version_patch</h3>
<pre>   $major = Tickit::version_major()
   $minor = Tickit::version_minor()
   $patch = Tickit::version_patch()
</pre>
<p>These non-exported functions query the version of the <i>libtickit</i> library that the module is linked to.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
