---
title: "ModPerl::RegistryCooker(3)"
name: "modperl-registrycooker"
section: "3"
letter: "m"
url: "/docs/linux/man/3-modperl-registrycooker/"
description: "ModPerl::RegistryCooker – Cook mod_perl 2.0 Registry Modules"
---

<p>ModPerl::RegistryCooker – Cook mod_perl 2.0 Registry Modules</p> <h2>Synopsis</h2>
<pre><code>  # shouldn't be used as-is but sub-classed first
  # see ModPerl::Registry for an example</code></pre><h2>Description</h2>
<p>&quot;ModPerl::RegistryCooker&quot; is used to create flexible and overridable registry modules which emulate mod_cgi for Perl scripts. The concepts are discussed in the manpage of the following modules: &quot;ModPerl::Registry&quot;, &quot;ModPerl::Registry&quot; and &quot;ModPerl::RegistryBB&quot;.</p>
<p>&quot;ModPerl::RegistryCooker&quot; has two purposes:</p>
<ul> <li>Provide ingredients that can be used by registry sub-classes</li> <li>Provide a default behavior, which can be overridden in sub-classed <p>META: in the future this functionality may move into a separate class.</p> </li>
</ul>
<p>Here are the current overridable methods:</p>
<p>META: these are all documented in RegistryCooker.pm, though not using pod. please help to port these to pod and move the descriptions here.</p>
<ul> <li><b>new()</b> <p>create the class's object, bless it and return it</p>  <pre>  my $obj = $class-&gt;new($r);
    </pre> <p>$class -- the registry class, usually &quot;__PACKAGE__&quot; can be used.</p> <p>$r -- &quot;Apache2::Request&quot; object.</p> <p>default: <b>new()</b></p> </li> <li><b>init()</b> <p>initializes the data object's fields: &quot;REQ&quot;, &quot;FILENAME&quot;, &quot;URI&quot;. Called from the <b>new()</b>.</p> <p>default: <b>init()</b></p> </li> <li><b>default_handler()</b> <p>default: <b>default_handler()</b></p> </li> <li><b>run()</b> <p>default: <b>run()</b></p> </li> <li><b>can_compile()</b> <p>default: <b>can_compile()</b></p> </li> <li><b>make_namespace()</b> <p>default: <b>make_namespace()</b></p> </li> <li><b>namespace_root()</b> <p>default: <b>namespace_root()</b></p> </li> <li><b>namespace_from()</b> <p>If &quot;namespace_from_uri&quot; is used and the script is called from the virtual host, by default the virtual host name is prepended to the uri when package name for the compiled script is created. Sometimes this behavior is undesirable, e.g., when the same (physical) script is accessed using the same path_info but different virtual hosts. In that case you can make the script compiled only once for all vhosts, by specifying:</p>  <pre>  $ModPerl::RegistryCooker::NameWithVirtualHost = 0;
    </pre> <p>The drawback is that it affects the global environment and all other scripts will be compiled ignoring virtual hosts.</p> <p>default: <b>namespace_from()</b></p> </li> <li><b>is_cached()</b> <p>default: <b>is_cached()</b></p> </li> <li><b>should_compile()</b> <p>default: <b>should_compile()</b></p> </li> <li><b>flush_namespace()</b> <p>default: <b>flush_namespace()</b></p> </li> <li><b>cache_table()</b> <p>default: <b>cache_table()</b></p> </li> <li><b>cache_it()</b> <p>default: <b>cache_it()</b></p> </li> <li><b>read_script()</b> <p>default: <b>read_script()</b></p> </li> <li><b>shebang_to_perl()</b> <p>default: <b>shebang_to_perl()</b></p> </li> <li><b>get_script_name()</b> <p>default: <b>get_script_name()</b></p> </li> <li><b>chdir_file()</b> <p>default: <b>chdir_file()</b></p> </li> <li><b>get_mark_line()</b> <p>default: <b>get_mark_line()</b></p> </li> <li><b>compile()</b> <p>default: <b>compile()</b></p> </li> <li><b>error_check()</b> <p>default: <b>error_check()</b></p> </li> <li><b>strip_end_data_segment()</b> <p>default: <b>strip_end_data_segment()</b></p> </li> <li><b>convert_script_to_compiled_handler()</b> <p>default: <b>convert_script_to_compiled_handler()</b></p> </li>
</ul> <h3>Special Predefined Functions</h3>
<p>The following functions are implemented as constants.</p>
<ul> <li><b>NOP()</b> <p>Use when the function shouldn't do anything.</p> </li> <li><b>TRUE()</b> <p>Use when a function should always return a true value.</p> </li> <li><b>FALSE()</b> <p>Use when a function should always return a false value.</p> </li>
</ul> <h2>Sub-classing Techniques</h2>
<p>To override the default &quot;ModPerl::RegistryCooker&quot; methods, first, sub-class &quot;ModPerl::RegistryCooker&quot; or one of its existing sub-classes, using &quot;use base&quot;. Second, override the methods.</p>
<p>Those methods that weren't overridden will be resolved at run time when used for the first time and cached for the future requests. One way to to shortcut this first run resolution is to use the symbol aliasing feature. For example to alias &quot;ModPerl::MyRegistry::flush_namespace&quot; as &quot;ModPerl::RegistryCooker::flush_namespace&quot;, you can do:</p>

<pre>  package ModPerl::MyRegistry;
  use base qw(ModPerl::RegistryCooker);
  *ModPerl::MyRegistry::flush_namespace =
      \&amp;ModPerl::RegistryCooker::flush_namespace;
  1;
</pre>
<p>In fact, it's a good idea to explicitly alias all the methods so you know exactly what functions are used, rather then relying on the defaults. For that purpose &quot;ModPerl::RegistryCooker&quot; class method <b>install_aliases()</b> can be used. Simply prepare a hash with method names in the current package as keys and corresponding fully qualified methods to be aliased for as values and pass it to <b>install_aliases()</b>. Continuing our example we could do:</p>

<pre>  package ModPerl::MyRegistry;
  use base qw(ModPerl::RegistryCooker);
  my %aliases = (
      flush_namespace =&gt; 'ModPerl::RegistryCooker::flush_namespace',
  );
  __PACKAGE__-&gt;install_aliases(\%aliases);
  1;
</pre>
<p>The values use fully qualified packages so you can mix methods from different classes.</p> <h2>Examples</h2>
<p>The best examples are existing core registry modules: &quot;ModPerl::Registry&quot;, &quot;ModPerl::Registry&quot; and &quot;ModPerl::RegistryBB&quot;. Look at the source code and their manpages to see how they subclass &quot;ModPerl::RegistryCooker&quot;.</p>
<p>For example by default &quot;ModPerl::Registry&quot; uses the script's path when creating a package's namespace. If for example you want to use a uri instead you can override it with:</p>

<pre>  *ModPerl::MyRegistry::namespace_from =
      \&amp;ModPerl::RegistryCooker::namespace_from_uri;
  1;
</pre>
<p>Since the &quot;namespace_from_uri&quot; component already exists in &quot;ModPerl::RegistryCooker&quot;. If you want to write your own method, e.g., that creates a namespace based on the inode, you can do:</p>

<pre>  sub namespace_from_inode {
      my $self = shift;
      return (stat $self-&gt;[FILENAME])[1];
  }
</pre>
<p>META: when $r-&gt;finfo will be ported it'll be more effecient. (stat $r-&gt;finfo)[1]</p> <h2>Authors</h2>
<p>Doug MacEachern</p>
<p>Stas Bekman</p> <h2>See Also</h2>
<p>&quot;ModPerl::Registry&quot;, &quot;ModPerl::RegistryBB&quot; and &quot;ModPerl::PerlRun&quot;.</p>
