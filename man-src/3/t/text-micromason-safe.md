---
title: "Text::MicroMason::Safe(3)"
name: "text-micromason-safe"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-micromason-safe/"
description: "Text::MicroMason::Safe – Compile all Templates in a Safe Compartment"
---

<p>Text::MicroMason::Safe – Compile all Templates in a Safe Compartment</p> <h2>SYNOPSIS</h2>
<p>Instead of using this class directly, pass its name to be mixed in:</p><pre><code>  use Text::MicroMason;
  my $mason = Text::MicroMason-&gt;new( -Safe );</code></pre><p>Use the standard compile and execute methods to parse and evaluate templates:</p><pre><code>  print $mason-&gt;compile( text=&gt;$template )-&gt;( @%args );
  print $mason-&gt;execute( text=&gt;$template, @args );</code></pre><p>Safe usage restricts templates from accessing your files or data:</p><pre><code>  print $mason-&gt;execute( text=&gt;"&lt;% qx! cat /etc/passwd ! %&gt;" ); # dies
  print $mason-&gt;execute( text=&gt;"The time is &lt;% time() %&gt;." ); # dies</code></pre><h2>DESCRIPTION</h2>
<p>This package adds support for Safe compartments to MicroMason, allowing you to restrict the operations that a template can perform.</p>
<p>By default, these safe calls prevent the code in a template from performing any system activity or accessing any of your other Perl code. Violations may result in either compile-time or run-time errors, so make sure you are using an eval block or the CatchErrors trait to catch exceptions.</p>

<pre>  use Text::MicroMason;
  my $mason = Text::MicroMason-&gt;new( -Safe );
  $result = eval { $mason-&gt;execute( text =&gt; $template ) };
</pre>
<p><b>Caution:</b> Although this appears to provide a significant amount of security for untrusted templates, please take this with a grain of salt. A bug in either this module or in the core Safe module could allow a clever attacker to defeat the protection. At least one bug in the Safe module has been found and fixed in years past, and there could be others.</p> <h3>Supported Attributes</h3>
<dl> 
<dt>safe</dt> 
<dd>Optional reference to a Safe compartment. If you do not provide this, one is generated for you. <p>To enable some operations or share variables or functions with the template code, create a Safe compartment and configure it before passing it in as the value of the &quot;safe&quot; attribute:</p>  <pre>  $safe = Safe-&gt;new();
  $safe-&gt;permit('time');
  $safe-&gt;share('$foo');
  $mason = Text::MicroMason-&gt;new( -Safe, safe =&gt; $safe );
  $result = eval { $mason-&gt;execute( text =&gt; $template ) };
    </pre> </dd> 
<dt>safe_methods</dt> 
<dd><b>IMPORTANT NOTE:</b> The &quot;safe_methods&quot; parameter is deprecated and will be removed in future versions of Text::MicroMason (unless a Safe and future-proof implementation can be found). If you use this parameter, you will receive a warning via carp: <p>&quot;* WARNING: safe_methods is deprecated; please see the pod&quot;</p> <p>This parameter works correctly with sufficiently old versions of the Safe module (prior to the release of perl 5.12.1), but modern versions of Safe make it impossible for a Safe compartment to run any code outside the compartment. Even with the object shared within the Safe compartment, there is currently no known way to call methods on it without defining the whole class within the compartment (which isn't safe).</p> <p>If anyone has an appropriately safe solution that will allow &quot;safe_methods&quot; to work, please submit a patch to the module maintainer. Also see t/32-safe.t for tests related to &quot;safe_methods&quot; that are currently being skipped.</p> <p>The following pod is provided for legacy purposes only. It is strongly recommended that you do not use this method. It is no longer allowed to call methods from within a &quot;Safe&quot; template, because it isn't actually safe.</p> <p>A space-separated string of methods names to be supported by the Safe::Facade.</p> <p>To control which Mason methods are available within the template, pass a &quot;safe_methods&quot; argument to <b>new()</b> followed by the method names in a space-separated string.</p> <p>For example, to allow templates to include other templates, using $m-&gt;execute or the &quot;&lt;&amp; file &amp;&gt;&quot; include syntax, you would need to allow the execute method. We'll also load the TemplateDir mixin with strict_root on to prevent inclusion of templates from outside the current directory.</p>  <pre>  # safe_methods is DEPRECATED, please see above
  $mason = Text::MicroMason-&gt;new( -Safe, safe_methods =&gt; 'execute', 
                                  -TemplateDir, strict_root =&gt; 1 );
    </pre> <p>If you're combining this with the Filters mixin, you'll also need to allow calls to the filter method; to allow multiple methods, join their names with spaces:</p>  <pre>  # safe_methods is DEPRECATED, please see above
  $mason = Text::MicroMason-&gt;new( -Safe, safe_methods =&gt; 'execute filter', 
                                  -TemplateDir, strict_root =&gt; 1,
                                  -Filters );
    </pre> </dd>
</dl> <h3>Private Methods</h3>
<dl> 
<dt><b>eval_sub()</b></dt> 
<dd>Instead of the <b>eval()</b> used by the base class, this calls <b>reval()</b> on a Safe compartment.</dd> 
<dt><b>safe_compartment()</b></dt> 
<dd>Returns the Safe compartment passed by the user or generates a new one.</dd> 
<dt><b>safe_facade()</b></dt> 
<dd>Generates an instance of the Safe::Facade equipped with only the methods listed in the safe_methods attribute.</dd>
</dl> <h3>Private Safe::Facade class</h3>
<p>Code compiled in a Safe compartment only has access to a limited version of the template compiler in the $m variable, and can not make changes to the attributes of the real MicroMason object. This limited object is an instance of the Text::MicroMason::Safe::Facade class and can only perform certain pre-defined methods.</p>
<dl> 
<dt><b>new()</b></dt> 
<dd>Creates a new hash-based instance mapping method names to subroutine references.</dd> 
<dt><b>facade_method()</b></dt> 
<dd>Calls a named method by looking up the corresponding subroutine and calling it.</dd> 
<dt><b>AUTOLOAD()</b></dt> 
<dd>Generates wrapper methods that call the <b>facade_method()</b> for any lowercase method name.</dd>
</dl> <h2>SEE ALSO</h2>
<p>For an overview of this templating framework, see Text::MicroMason.</p>
<p>This is a mixin class intended for use with Text::MicroMason::Base.</p>
<p>For distribution, installation, support, copyright and license information, see Text::MicroMason::Docs::ReadMe.</p>
