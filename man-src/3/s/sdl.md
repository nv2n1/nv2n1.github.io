---
title: "SDL(3)"
name: "sdl"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl/"
description: "SDL – Simple DirectMedia Layer for Perl"
---

<p>SDL – Simple DirectMedia Layer for Perl</p> <h2>CATEGORY</h2>
<p>Core</p> <h2>SYNOPSIS</h2>
<pre><code> use SDL;</code></pre><h2>DESCRIPTION</h2>
<p>SDL_perl is a package of Perl modules that provide both functional and object oriented interfaces to the Simple DirectMedia Layer for Perl 5. This package takes some liberties with the SDL API, and attempts to adhere to the spirit of both the SDL and Perl. This document describes the low-level functional SDL Perl API. For the object oriented programming interface please see the documentation provided on a per-class basis.</p> <h2>CONSTANTS</h2>
<p>The constants are not exported by default. You can export them by doing:</p>

<pre> use SDL ':all';
</pre>
<p>or access them directly:</p>

<pre> SDL::SDL_INIT_AUDIO;
</pre>
<p>or by choosing the export tags below:</p>
<p>Export tag: ':init'</p>

<pre> SDL_INIT_AUDIO
 SDL_INIT_VIDEO
 SDL_INIT_CDROM
 SDL_INIT_EVERYTHING
 SDL_INIT_NOPARACHUTE
 SDL_INIT_JOYSTICK
 SDL_INIT_TIMER
</pre> <h2>METHODS</h2> <h3>init</h3>
<pre> SDL::init( $flags );
</pre>
<p>As with the C language API, SDL Perl initializes the SDL environment with the &quot;SDL::init&quot; subroutine. This routine takes a mode flag constructed through the bitwise OR product of the &quot;SDL_INIT_*&quot; constants. The $flags tell &quot;SDL::init&quot; which subsystems to initialize.</p>

<pre> SDL::init(SDL_INIT_AUDIO | SDL_INIT_JOYSTICK);
</pre>
<p>&quot;SDL::init&quot; returns 0 on success, or -1 on error.</p> <h3>init_sub_system</h3>
<pre> SDL::init_sub_system( $flags );
</pre>
<p>After SDL has been initialized with &quot;SDL::init&quot; you may initialize any uninitialized subsystems with &quot;SDL::init_sub_system&quot;. The $flags tell &quot;SDL::init_sub_system&quot; which subsystems to initialize, and are taken in the same way as &quot;SDL::init&quot;.</p>
<p>&quot;SDL::init_sub_system&quot; returns 0 on success, or -1 on error.</p> <h3>quit_sub_system</h3>
<pre> SDL::quit_sub_system( $flags );
</pre>
<p>&quot;SDL::quit_sub_system&quot; allows you to shut down a subsystem that has been previously initialized by &quot;SDL::init&quot; or &quot;SDL::init_sub_system&quot;. The $flags tell &quot;SDL::quit_sub_system&quot; which subsystems to shut down, and are taken in the same way as &quot;SDL::init&quot;.</p>
<p>&quot;SDL::quit_sub_system&quot; doesn't return any values.</p> <h3>quit</h3>
<pre> SDL::quit;
</pre>
<p>&quot;SDL::quit&quot; Shuts down all SDL subsystems, unloads the dynamically linked library and frees the allocated resources.</p>
<p><b>Note:</b> This will be called automatically when Perl exits. You don't need to call this, except if you want to initialize SDL again after this.</p>
<p>&quot;SDL::quit&quot; doesn't return any values.</p> <h3>was_init</h3>
<pre> my $flags = SDL::was_init( $flags );
</pre>
<p>&quot;SDL::was_init&quot; allows you to see which SDL subsystems have been initialized. The $flags tell &quot;SDL::was_init&quot; which subsystems to check, and are taken in the same way as &quot;SDL::init&quot;.</p>
<p>&quot;SDL::was_init&quot; returns a mask of the initialized subsystems it checks. If $flags is 0 or &quot;SDL_INIT_EVERYTHING&quot;, a mask of all initialized subsystems will be returned (this does not include &quot;SDL_INIT_EVENTTHREAD&quot; or &quot;SDL_INIT_NOPARACHUTE&quot;).</p>

<pre> use SDL ':all';
 my $mask = SDL::was_init(SDL_INIT_AUDIO | SDL_INIT_JOYSTICK);
 if($mask &amp; SDL_INIT_AUDIO and $mask &amp; SDL_INIT_JOYSTICK) {
     # Both subsystems are initialized!
 }
</pre> <h3>get_error</h3>
<pre> my $error = SDL::get_error;
</pre>
<p>Returns a scalar value containing the last error message set by the SDL library (if any).</p> <h3>set_error_real</h3>
<pre> SDL::set_error_real( $printf_format, @values )
</pre>
<p>&quot;SDL::set_error_real&quot; sets the SDL error to a &quot;printf&quot; style formatted string.</p>
<p>&quot;SDL::set_error_real&quot; doesn't return any values.</p> <h3>clear_error</h3>
<pre> SDL::clear_error;
</pre>
<p>&quot;SDL::clear_error&quot; deletes all information about the last SDL error. This is useful if the error has been handled by the program.</p>
<p>&quot;SDL::clear_error&quot; doesn't return any values.</p> <h3>version</h3>
<pre> my $version = SDL::version;
</pre>
<p>Returns an &quot;SDL::Version&quot; object of the SDL library at compile-time.</p>

<pre> use SDL;
 use SDL::Version;
 my $v = SDL::version;
 printf(&quot;got version: %d.%d.%d\n&quot;, $v-&gt;major, $v-&gt;minor, $v-&gt;patch);
</pre> <h3>linked_version</h3>
<p>&quot;SDL::linked_version&quot; works in the same way as &quot;SDL::version&quot;, but returns an &quot;SDL::Version&quot; object of the SDL library at link-time.</p> <h3>get_ticks</h3>
<pre> my $ticks = SDL::get_ticks;
</pre>
<p>Returns the number of milliseconds since SDL library initialization. This value wraps around if the program runs for more than 49.7 days</p> <h3>get_handle</h3>
<pre> my $win32_handle = SDL::get_handle;
</pre>
<p>A video surface must be inited to get a handle.</p> <h3>delay</h3>
<pre> SDL::delay( $ms );
</pre>
<p>&quot;SDL::delay&quot; waits the specified number of milliseconds before returning. The actual delay may be longer than specified depending on the underlying OS.</p>
<p>&quot;SDL::delay&quot; doesn't return anything.</p>

<pre> # Delay for half a second
 SDL::delay(500);
</pre> <h2>SDL Manual: Getting Started</h2>
<p>A new book has been started to provide a complete tutorial for SDL. See &lt;http://bit.ly/hvxc9V&gt;.</p> <h2>AUTHORS</h2> <h3>Project Founder</h3>
<p>David J. Goehrig</p> <h3>Current Maintainers</h3>
<p>Kartik Thakore (kthakore)</p>
<p>Tobias Leich (FROGGS)</p> <h3>Core Developers and Contributors</h3>
<p>The following people have dedicated blood sweat and tears to making SDL Perl possible.</p>
<p>See the impact graph &lt;https://github.com/PerlGameDev/SDL/graphs/impact&gt; on our github repository.</p>
<p>Andy Bakun &lt;sdlperl@thwartedefforts.org&gt;</p>
<p>Benedikt Meurer &lt;bmeurer@fwdn.de&gt;</p>
<p>Blaise Roth (Blaizer) &lt;blaizer@cpan.org&gt;</p>
<p>Breno G. de Oliveira (garu)</p>
<p>Brian Cassidy (bricas)</p>
<p>chromatic &lt;chromatic@wgz.org&gt;</p>
<p>Daniel Mantovani &lt;daniel.oliveira.mantovani@gmail.com&gt;</p>
<p>Daniel Ruoso http://daniel.ruoso.com/</p>
<p>David J. Goehrig &lt;dgoehrig@cpan.org&gt;</p>
<p>Dustin Mays (dorkfish) &lt;dork.fish.wat.@gmail.com&gt;</p>
<p>Fedora</p>
<p>Gabor Szabo (szabgab) &lt;szabgab@gmail.com&gt;</p>
<p>Guillaue Cottenceau (gc) &lt;gc@mandrakesoft.com&gt;</p>
<p>Heikki MehtÃnen (hmehta/hejki) &lt;heikki@mehtanen.fi&gt;</p>
<p>James King</p>
<p>James Wright &lt;jwright@cpan.org&gt;</p>
<p>Jeffrey T. Palmer (jtpalmer) &lt;jeffrey.t.palmer@gmail.com&gt;</p>
<p>Kartik Thakore (kthakore) &lt;thakore.kartik@gmail.com&gt;</p>
<p>KatrinaTheLamia</p>
<p>kmx &lt;kmx@cpan.org&gt;</p>
<p>Luke</p>
<p>Michael Lamertz &lt;mike@perl-ronin.de&gt;</p>
<p>morgoth.666</p>
<p>Peter BARABAS &lt;z0d@artifact.hu&gt;</p>
<p>Russell Valentine &lt;russ_allegro@yahoo.com&gt;</p>
<p>Ryan Hanlon</p>
<p>Stephane Desneux &lt;sdx@desneux.com&gt;</p>
<p>Tels &lt;http://www.bloodgate.com&gt;</p>
<p>Thomas Tongue</p>
<p>Tobias Leich (FROGGS)</p>
<p>Tony C</p>
<p>Yuval Kogman (nothingmuch)</p>
<p>Wayne Keenan &lt;wayne@metaverse.fsnet.co.uk&gt;</p>
<p>If you would like to contribute to SDL Perl, please post a message on the mailing list:</p>
<p>sdl-devel@perl.org</p>
<p>And request access to the github repository. Or drop us a line on #sdl over at irc.perl.org</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2002-2010 SDL Authors as listed above, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
