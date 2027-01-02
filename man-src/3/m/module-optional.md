---
title: "Module::Optional(3)"
name: "module-optional"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-optional/"
description: "Module::Optional – Breaking module dependency chains"
---

<p>Module::Optional – Breaking module dependency chains</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bar::Dummy qw();
  use Module::Optional Bar;</code></pre><h2>ABSTRACT</h2>
<p>This module provides a way of using a module which may or may not be installed on the target machine. If the module is available it behaves as a straight use. If the module is not available, subs are repointed to their equivalents in a dummy namespace.</p> <h2>DESCRIPTION</h2>
<p>Suppose you are the developer of module &quot;Foo&quot;, which uses functionality from the highly controversial module &quot;Bar&quot;. You actually quite like &quot;Bar&quot;, and want to reuse its functionality in your &quot;Foo&quot; module. But, many people will refuse to install &quot;Foo&quot; as it needs &quot;Bar&quot;. Maybe &quot;Bar&quot; is failing tests or is misbehaving on some platforms.</p>
<p>Making &quot;Bar&quot; an optional module will allow users to run &quot;Foo&quot; that don't have &quot;Bar&quot; installed. For Module::Build users, this involves changing the status of the &quot;Bar&quot; dependency from &quot;requires&quot; to &quot;recommends&quot;.</p>
<p>To use this module, you need to set up a namespace &quot;Bar::Dummy&quot;. The recommended way of doing this is to ship lib/Bar/Dummy.pm with your module. This could be shipped as a standalone module. A dummy module for &quot;Params::Validate&quot; is shipped with Module::Optional, as this was the original motivation for the module. If there are other common candidates for dummying, petition me, and I'll include them in the Module::Optional distribution.</p> <h3>Using an optional module</h3>
<p>Place the lines of code in the following order:</p>

<pre>  use Bar::Dummy qw();
  use Module::Optional qw(Bar quux wibble wobble);
</pre>
<p>Always set up the dummy module first, but don't import anything - this is to avoid warnings about redefined subroutines if the real Bar is installed on the target machine. Module::Optional will do the importing: quux wibble and wobble from the real Bar if it exists, or from Bar::Dummy if it doesn't.</p> <h3>Asking for a module version</h3>
<p>If you need a version of the module or later, this can be done thus:</p>

<pre>  use Bar::Dummy qw();
  use Module::Optional qw(Bar 0.07 quux wibble wobble);
</pre>
<p>If version 0.07 or later of Bar is not available, the dummy is used.</p> <h3>Suppressing the module</h3>
<p>You will probably be developing your module on a platform that does have Bar installed (I hope). However, you need to be able to tell what happens on systems without Bar. To do this, run the following (example is Unix):</p>

<pre>  MODULE_OPTIONAL_SKIP=1 make test
</pre>
<p>You also want to do this in tests for the dummy module that you are providing. (You are providing tests for this module?) This can easily be done with a begin block at the top of the test:</p>

<pre>  BEGIN {
      local $ENV{MODULE_OPTIONAL_SKIP} = 1;
      use Module::Optional qw(Params::Validate);
  }
</pre> <h3>Writing a ::Dummy Module</h3>
<p>You provide a namespace suffixed with ::Dummy containing subs corresponding to all the subs and method calls for the optional module. You should also provide the same exports as the module itself performs.</p>
<p>Adhere strictly to any prototypes in the optional module.</p>
<p>An example of a dummy module is Params::Validate::Dummy, provided in this distribution.</p> <h2>INTERNALS</h2>
<p>Module::Optional performs two types of redirection for the missing module. Firstly via @ISA inheritance - Foo::Bar inherits from Foo::Bar::Dummy.</p>
<p>Secondly, an AUTOLOAD method is added to Foo::Bar, which will catch calls to subs in this namespace.</p> <h2>BUGS</h2>
<p>Please report bugs to rt.cpan.org by posting to bugs-module-optional@rt.cpan.org or visiting https://rt.cpan.org/Public/Dist/Display.html?Name=Module-Optional.</p> <h2>AUTHOR</h2>
<pre>        Ivor Williams
        ivorw-mod-opt at xemaps.com
</pre> <h2>COPYRIGHT</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>SEE ALSO</h2>
<p>Test::MockModule, Module::Pluggable, Module::Build.</p>
