---
title: "Module::Build::SDL(3)"
name: "module-build-sdl"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-build-sdl/"
description: "Module::Build::SDL – Module::Build subclass for building SDL apps/games [not stable yet]"
---

<p>Module::Build::SDL – Module::Build subclass for building SDL apps/games [not stable yet]</p> <h2>SYNOPSIS</h2>
<p>When creating a new SDL application/game you can create Build.PL like this:</p><pre><code> use Module::Build::SDL;
   
 my $builder = Module::Build::SDL-&gt;new(
     module_name   =&gt; 'Games::Demo',
     dist_version  =&gt; '1.00',
     dist_abstract =&gt; 'Demo game based on Module::Build::SDL',
     dist_author   =&gt; 'coder@cpan.org',
     license       =&gt; 'perl',
     requires      =&gt; {
         'SDL'     =&gt; 0,
     },
     #+ others Module::Build options
 )-&gt;create_build_script();</code></pre><p>Once you have created a SDL application/game via Module::Build::SDL as described above you can use some extra build targets/actions:</p><ul> <li>you can create a PAR distribution like:  <pre> $ perl ./Build.PL
 $ ./Build
 $ ./Build par
    </pre> <p>There are some extra parameters related to 'par' action you can pass to Module::Build::SDL-&gt;<b>new()</b>:</p>  <pre> parinput  =&gt; 'bin/scriptname.pl'
 paroutput =&gt; 'filename.par.exe',
 parlibs   =&gt; [ qw/SDL SDL_main SDL_gfx/ ],  #external libraries (.so/.dll) to be included into PAR
 parmods   =&gt; [ qw/Module::A Module::B/ ],   #extra modules to be included into PAR
    </pre> </li> <li>to run the game from distribution directory you can use:  <pre> $ perl ./Build.PL
 $ ./Build
 $ ./Build run
    </pre> </li> <li>TODO: maybe some additional actions: parexe, parmsi, deb, rpm</li>
</ul><h2>DESCRIPTION</h2>
<p>Module::Build::SDL is a subclass of Module::Build created to make easy some tasks specific to SDL applications - e.g. packaging SDL application/game into PAR archive.</p> <h2>APPLICATION/GAME LAYOUT</h2>
<p>Module::Build::SDL expects the following layout in project directory:</p>

<pre> #example: game with the main *.pl script + data files + modules (*.pm)
 Build.PL
 lib/
     Games/
           Demo.pm
 bin/
     game-script.pl
 data/
     whatever_data_files_you_need.jpg
</pre>
<p>the most simple game should look like:</p>

<pre> #example: simple one-script apllication/game
 Build.PL
 bin/
    game-script.pl
</pre>
<p>In short - there are 3 expected subdirectories:</p>
<ul> <li><b>bin</b> - one or more perl scripts (*.pl) to start the actual application/game</li> <li><b>lib</b> - application/game specific modules (*.pm) organized in dir structure in &quot;usual perl manners&quot;</li> <li><b>data</b> - directory for storing application data (pictures, sounds etc.). This subdirectory is handled as a &quot;ShareDir&quot; (see File::ShareDir for more details)</li> <li>As the project is (or could be) composed as a standard perl distribution it also support standard subdirectory <b>'t'</b> (with tests).</li>
</ul> <h2>RULES TO FOLLOW</h2>
<p>When creating a SDL application/game based on Module::Build::SDL it is recommended to follow these rules:</p>
<ul> <li>Use the name for your game from <i>Games::*</i> namespace; it will make the later release to CPAN much easier.</li> <li>Put all data files into <b>data</b> subdirectory and access the <b>data</b> subdir only via File::ShareDir (namely by calling <b>distdir()</b> function)</li> <li>TODO: maybe add more</li>
</ul>
