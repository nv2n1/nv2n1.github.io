---
title: "Perl::OSType(3)"
name: "perl-ostype"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-ostype/"
description: "Perl::OSType – Map Perl operating system names to generic types"
---

<p>Perl::OSType – Map Perl operating system names to generic types</p> <h2>VERSION</h2>
<p>version 1.010</p> <h2>SYNOPSIS</h2>
<pre><code>  use Perl::OSType ':all';
  $current_type = os_type();
  $other_type = os_type('dragonfly'); # gives 'Unix'</code></pre><h2>DESCRIPTION</h2>
<p>Modules that provide OS-specific behaviors often need to know if the current operating system matches a more generic type of operating systems. For example, 'linux' is a type of 'Unix' operating system and so is 'freebsd'.</p>
<p>This module provides a mapping between an operating system name as given by $^O and a more generic type. The initial version is based on the OS type mappings provided in Module::Build and ExtUtils::CBuilder. (Thus, Microsoft operating systems are given the type 'Windows' rather than 'Win32'.)</p> <h2>USAGE</h2>
<p>No functions are exported by default. The export tag &quot;:all&quot; will export all functions listed below.</p> <h3><b>os_type()</b></h3>
<pre>  $os_type = os_type();
  $os_type = os_type('MSWin32');
</pre>
<p>Returns a single, generic OS type for a given operating system name. With no arguments, returns the OS type for the current value of $^O. If the operating system is not recognized, the function will return the empty string.</p> <h3><b>is_os_type()</b></h3>
<pre>  $is_windows = is_os_type('Windows');
  $is_unix    = is_os_type('Unix', 'dragonfly');
</pre>
<p>Given an OS type and OS name, returns true or false if the OS name is of the given type. As with &quot;os_type&quot;, it will use the current operating system as a default if no OS name is provided.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>Devel::CheckOS</dd>
</dl> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;https://github.com/Perl-Toolchain-Gang/Perl-OSType/issues&gt;. You will be notified automatically of any progress on your issue.</p> <h3>Source Code</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;https://github.com/Perl-Toolchain-Gang/Perl-OSType&gt;</p>

<pre>  git clone https://github.com/Perl-Toolchain-Gang/Perl-OSType.git
</pre> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Chris 'BinGOs' Williams &lt;chris@bingosnet.co.uk&gt;</li> <li>David Golden &lt;xdg@xdg.me&gt;</li> <li>Graham Ollis &lt;plicease@cpan.org&gt;</li> <li>Jonas B. Nielsen &lt;jonasbn@hoarfrost.local&gt;</li> <li>Owain G. Ainsworth &lt;oga@nicotinebsd.org&gt;</li> <li>Paul Green &lt;Paul.Green@stratus.com&gt;</li> <li>Piotr Roszatycki &lt;piotr.roszatycki@gmail.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by David Golden.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
