---
title: "Alien::SDL(3)"
name: "alien-sdl"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-sdl/"
description: "Alien::SDL – building, finding and using SDL binaries"
---

<p>Alien::SDL – building, finding and using SDL binaries</p> <h2>VERSION</h2>
<p>Version 1.446</p> <h2>SYNOPSIS</h2>
<p>Alien::SDL tries (in given order) during its installation:</p><ul> <li>When given &quot;--with-sdl-config&quot; option use specified sdl-config script to locate SDL libs.  <pre> perl Build.PL --with-sdl-config=/opt/sdl/bin/sdl-config
    </pre> <p>or using default script name 'sdl-config' by running:</p>  <pre> perl Build.PL --with-sdl-config
    </pre> <p><b>IMPORTANT NOTE:</b> Using --with-sdl-config avoids considering any other build methods; no prompt with other available build options.</p> </li> <li>Locate an already installed SDL via 'sdl-config' script.</li> <li>Check for SDL libs in directory specified by SDL_INST_DIR variable. In this case the module performs SDL library detection via '$SDL_INST_DIR/bin/sdl-config' script.  <pre> SDL_INST_DIR=/opt/sdl perl ./Build.PL
    </pre> </li> <li>Download prebuilt SDL binaries (if available for your platform).</li> <li>Build SDL binaries from source codes (if possible on your system).</li>
</ul><p>Later you can use Alien::SDL in your module that needs to link agains SDL and/or related libraries like this:</p><pre><code>    # Sample Makefile.pl
    use ExtUtils::MakeMaker;
    use Alien::SDL;
    WriteMakefile(
      NAME         =&gt; 'Any::SDL::Module',
      VERSION_FROM =&gt; 'lib/Any/SDL/Module.pm',
      LIBS         =&gt; Alien::SDL-&gt;config('libs', [-lAdd_Lib]),
      INC          =&gt; Alien::SDL-&gt;config('cflags'),
      # + additional params
    );</code></pre><h2>DESCRIPTION</h2>
<p>Please see Alien for the manifesto of the Alien namespace.</p>
<p>In short &quot;Alien::SDL&quot; can be used to detect and get configuration settings from an installed SDL and related libraries. Based on your platform it offers the possibility to download and install prebuilt binaries or to build SDL &amp; co. from source codes.</p>
<p>The important facts:</p>
<ul> <li>The module does not modify in any way the already existing SDL installation on your system.</li> <li>If you reinstall SDL libs on your system you do not need to reinstall Alien::SDL (providing that you use the same directory for the new installation).</li> <li>The prebuild binaries and/or binaries built from sources are always installed into perl module's 'share' directory.</li> <li>If you use prebuild binaries and/or binaries built from sources it happens that some of the dynamic libraries (*.so, *.dll) will not be automatically loadable as they will be stored somewhere under perl module's 'share' directory. To handle this scenario Alien::SDL offers some special functionality (see below).</li>
</ul> <h2>METHODS</h2> <h3><b>config()</b></h3>
<p>This function is the main public interface to this module. Basic functionality works in a very similar maner to 'sdl-config' script:</p>

<pre>    Alien::SDL-&gt;config('prefix');   # gives the same string as 'sdl-config --prefix'
    Alien::SDL-&gt;config('version');  # gives the same string as 'sdl-config --version'
    Alien::SDL-&gt;config('libs');     # gives the same string as 'sdl-config --libs'
    Alien::SDL-&gt;config('cflags');   # gives the same string as 'sdl-config --cflags'
</pre>
<p>On top of that this function supports special parameters:</p>

<pre>    Alien::SDL-&gt;config('ld_shared_libs');
</pre>
<p>Returns a list of full paths to shared libraries (*.so, *.dll) that will be required for running the resulting binaries you have linked with SDL libs.</p>

<pre>    Alien::SDL-&gt;config('ld_paths');
</pre>
<p>Returns a list of full paths to directories with shared libraries (*.so, *.dll) that will be required for running the resulting binaries you have linked with SDL libs.</p>

<pre>    Alien::SDL-&gt;config('ld_shlib_map');
</pre>
<p>Returns a reference to hash of value pairs '&lt;libnick&gt;' =&gt; '&lt;full_path_to_shlib'&gt;, where '&lt;libnick&gt;' is shortname for SDL related library like: SDL, SDL_gfx, SDL_net, SDL_sound ... + some non-SDL shortnames e.g. smpeg, jpeg, png.</p>
<p>NOTE: config('ld_&lt;something&gt;') return an empty list/hash if you have decided to use SDL libraries already installed on your system. This concerns 'sdl-config' detection and detection via '$SDL_INST_DIR/bin/sdl-config'.</p> <h3><b>check_header()</b></h3>
<p>This function checks the availability of given header(s) when using compiler options provided by &quot;Alien::SDL-&gt;config('cflags')&quot;.</p>

<pre>    Alien::SDL-&gt;check_header('SDL.h');
    Alien::SDL-&gt;check_header('SDL.h', 'SDL_net.h');
</pre>
<p>Returns 1 if all given headers are available, 0 otherwise.</p> <h3><b>get_header_version()</b></h3>
<p>Tries to find a header file specified as a param in SDL prefix direcotry and based on &quot;#define&quot; macros inside this header file tries to get a version triplet.</p>

<pre>    Alien::SDL-&gt;get_header_version('SDL_mixer.h');
    Alien::SDL-&gt;get_header_version('SDL_version.h');
    Alien::SDL-&gt;get_header_version('SDL_gfxPrimitives.h');
    Alien::SDL-&gt;get_header_version('SDL_image.h');
    Alien::SDL-&gt;get_header_version('SDL_mixer.h');
    Alien::SDL-&gt;get_header_version('SDL_net.h');
    Alien::SDL-&gt;get_header_version('SDL_ttf.h');
    Alien::SDL-&gt;get_header_version('smpeg.h');
</pre>
<p>Returns string like '1.2.3' or undef if not able to find and parse version info.</p> <h2>BUGS</h2>
<p>Please post issues and bugs at &lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Alien-SDL&gt;</p> <h2>AUTHOR</h2>
<pre>    Kartik Thakore
    CPAN ID: KTHAKORE
    Thakore.Kartik@gmail.com
    http://yapgh.blogspot.com
</pre> <h2>ACKNOWLEDGEMENTS</h2>
<pre>    kmx - complete redesign between versions 0.7.x and 0.8.x
</pre> <h2>COPYRIGHT</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
