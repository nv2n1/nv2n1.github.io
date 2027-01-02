---
title: "Path::IsDev(3)"
name: "path-isdev"
section: "3"
letter: "p"
url: "/docs/linux/man/3-path-isdev/"
description: "Path::IsDev – Determine if a given Path resembles a development source tree"
---

<p>Path::IsDev – Determine if a given Path resembles a development source tree</p> <h2>VERSION</h2>
<p>version 1.001003</p> <h2>SYNOPSIS</h2>
<pre><code>    use Path::IsDev qw(is_dev);
    if( is_dev('/some/path') ) {
        ...
    } else {
        ...
    }</code></pre><h2>DESCRIPTION</h2>
<p>This module is more or less a bunch of heuristics for determining if a given path is a development tree root of some kind.</p>
<p>This has many useful applications, notably ones that require behaviours for &quot;installed&quot; modules to be different to those that are still &quot;in development&quot;</p> <h2>FUNCTIONS</h2> <h3>debug</h3>
<p>Debug callback.</p>
<p>To enable debugging:</p>

<pre>    export PATH_ISDEV_DEBUG=1
</pre> <h3>&quot;is_dev&quot;</h3>
<p>Using an &quot;import&quot;'ed &quot;is_dev&quot;:</p>

<pre>    if( is_dev( $path ) ) {
    }
</pre>
<p>Though the actual heuristics used will be based on how &quot;import&quot; was called.</p>
<p>Additionally, you can call</p>

<pre>    Path::IsDev::is_dev
</pre>
<p>without &quot;import&quot;ing anything, and it will behave exactly the same as if you'd imported it using</p>

<pre>    use Path::IsDev qw( is_dev );
</pre>
<p>That is, no &quot;set&quot; specification is applicable, so you'll only get the &quot;default&quot;.</p> <h2>UNDERSTANDING AND DEBUGGING THIS MODULE</h2>
<p>Understanding how this module works, is critical to understand where you can use it, and the consequences of using it.</p>
<p>This module operates on a very simplistic level, and its easy for false-positives to occur.</p>
<p>There are two types of Heuristics, Postive/Confirming Heuristics, and Negative/Disconfirming Heuristics.</p>
<p>Positive Heuristics and Negative Heuristics are based solely on the presence of specific marker files in a directory, or special marker directories.</p>
<p>For instance, the files &quot;META.yml&quot;, &quot;Makefile.PL&quot;, and &quot;Build.PL&quot; are all <b>Positive Heuristic</b> markers, because their presence often indicates a &quot;root&quot; of a development tree.</p>
<p>And for instance, the directories &quot;t/&quot;, &quot;xt/&quot; and &quot;.git/&quot; are also <b>Positive Heuristic</b> markers, because these structures are common in &quot;perl&quot; development trees, and uncommon in install trees.</p>
<p>However, these markers sometimes go wrong, for instance, consider you have a &quot;local::lib&quot; or &quot;perlbrew&quot; install in $HOME</p>

<pre>    $HOME/
    $HOME/lib/
    $HOME/perl5/perls/perl-5.19.3/lib/site_perl/
</pre>
<p>Etc.</p>
<p>Under normal circumstances, neither $HOME nor those 3 paths are considered &quot;dev&quot;.</p>
<p>However, all it takes to cause a false positive, is for somebody to install a &quot;t&quot; or &quot;xt&quot; directory, or a marker file in one of the above directories for &quot;path_isdev($dir)&quot; to return true.</p>
<p>This may not be a problem, at least, until you use &quot;Path::FindDev&quot; which combines &quot;Path::IsDev&quot; with recursive up-level traversal.</p>

<pre>    $HOME/
    $HOME/lib/
    $HOME/perl5/perls/perl-5.19.3/lib/site_perl/
    find_dev('$HOME/perl5/perls/perl-5.19.3/lib/site_perl/') # returns false, because it is not inside a dev directory
    mkdir $HOME/t
    find_dev('$HOME/perl5/perls/perl-5.19.3/lib/site_perl/') # returns $HOME, because $HOME/t exists.
</pre>
<p>And it is this kind of problem that usually catches people off guard.</p>

<pre>    PATH_ISDEV_DEBUG=1 \
        perl -Ilib -MPath::FindDev=find_dev \
        -E &quot;say find_dev(q{/home/kent/perl5/perlbrew/perls/perl-5.19.3/lib/site_perl})&quot;
    ...
    [Path::IsDev=0] + ::Tool::Dzil =&gt; 0 : dist.ini does not exist
    [Path::IsDev=0] + ::Tool::MakeMaker =&gt; 0 : Makefile.PL does not exist
    [Path::IsDev=0] + ::Tool::ModuleBuild =&gt; 0 : Build.PL does not exist
    [Path::IsDev=0] + ::META =&gt; 0 : META.json does not exist
    [Path::IsDev=0] + ::META =&gt; 1 : META.yml exists
    [Path::IsDev=0] + ::META =&gt; 1 : /home/kent/perl5/META.yml is a file
    [Path::IsDev=0] + ::META matched path /home/kent/perl5
    /home/kent/perl5
</pre>
<p>Whoops!.</p>

<pre>    [Path::IsDev=0] + ::META =&gt; 1 : META.yml exists
    [Path::IsDev=0] + ::META =&gt; 1 : /home/kent/perl5/META.yml is a file
</pre>
<p>No wonder!</p>

<pre>    rm /home/kent/perl5/META.yml
    PATH_ISDEV_DEBUG=1 \
        perl -Ilib -MPath::FindDev=find_dev \
        -E &quot;say find_dev(q{/home/kent/perl5/perlbrew/perls/perl-5.19.3/lib/site_perl})&quot;
    ...
    [Path::IsDev=0] Matching /home/kent/perl5
    ...
    [Path::IsDev=0] + ::TestDir =&gt; 0 : xt does not exist
    [Path::IsDev=0] + ::TestDir =&gt; 1 : t exists
    [Path::IsDev=0] + ::TestDir =&gt; 1 : /home/kent/perl5/t is a dir
    [Path::IsDev=0] + ::TestDir matched path /home/kent/perl5
    /home/kent/perl5
</pre>
<p>Double whoops!</p>

<pre>    [Path::IsDev=0] + ::TestDir =&gt; 1 : t exists
    [Path::IsDev=0] + ::TestDir =&gt; 1 : /home/kent/perl5/t is a dir
</pre>
<p>And you could keep doing that until you rule out all the bad heuristics in your tree.</p>
<p>Or, you could use a negative heuristic.</p>

<pre>    touch /home/kent/perl5/.path_isdev_ignore
    PATH_ISDEV_DEBUG=1 \
        perl -Ilib -MPath::FindDev=find_dev \
        -E &quot;say find_dev(q{/home/kent/perl5/perlbrew/perls/perl-5.19.3/lib/site_perl})&quot;
    ...
    [Path::IsDev=0] Matching /home/kent/perl5
    [Path::IsDev=0] - ::IsDev::IgnoreFile =&gt; 1 : .path_isdev_ignore exists
    [Path::IsDev=0] - ::IsDev::IgnoreFile =&gt; 1 : /home/kent/perl5/.path_isdev_ignore is a file
    [Path::IsDev=0] - ::IsDev::IgnoreFile excludes path /home/kent/perl5
    [Path::IsDev=0] no match found
    ...
    [Path::IsDev=0] Matching /
    ...
    [Path::IsDev=0] no match found
</pre>
<p>Success!</p>

<pre>    [Path::IsDev=0] - ::IsDev::IgnoreFile =&gt; 1 : .path_isdev_ignore exists
    [Path::IsDev=0] - ::IsDev::IgnoreFile =&gt; 1 : /home/kent/perl5/.path_isdev_ignore is a file
</pre> <h2>HEURISTICS</h2> <h3>Negative Heuristics bundled with this distribution</h3>
<p>Just remember, a <b>Negative</b> Heuristic <b>excludes the path it is associated with</b></p>
<dl> 
<dt>•</dt> 
<dd>&quot;IsDev::IgnoreFile&quot; - &quot;.path_isdev_ignore&quot;</dd>
</dl> <h3>Positive Heuristics bundled with this distribution</h3>
<ul> <li>&quot;Changelog&quot; - Files matching &quot;Changes&quot;, &quot;Changelog&quot;, and similar, case insensitive, extensions optional.</li> <li>&quot;DevDirMarker&quot; - explicit &quot;.devdir&quot; file to indicate a project root.</li> <li>&quot;META&quot; - &quot;META.yml&quot;/&quot;META.json&quot;</li> <li>&quot;MYMETA&quot; - &quot;MYMETA.yml&quot;/&quot;MYMETA.json&quot;</li> <li>&quot;Makefile&quot; - Any &quot;Makefile&quot; format documented supported by GNU Make</li> <li>&quot;TestDir&quot; - A directory called either &quot;t/&quot; or &quot;xt/&quot;</li> <li>&quot;Tool::DZil&quot; - A &quot;dist.ini&quot; file</li> <li>&quot;Tool::MakeMaker&quot; - A &quot;Makefile.PL&quot; file</li> <li>&quot;Tool::ModuleBuild&quot; - A &quot;Build.PL&quot; file</li> <li>&quot;VCS::Git&quot; - A &quot;.git&quot; directory</li>
</ul> <h2>HEURISTIC SETS</h2> <h3>Heuristic Sets Bundled with this distribution</h3>
<dl> 
<dt>•</dt> 
<dd>&quot;Basic&quot; - The basic heuristic set that contains most, if not all heuristics.</dd>
</dl> <h2>ADVANCED USAGE</h2> <h3>Custom Sets</h3>
<p>&quot;Path::IsDev&quot; has a system of &quot;sets&quot; of Heuristics, in order to allow for pluggable and flexible heuristic types.</p>
<p>Though, for the vast majority of cases, this is not required.</p>

<pre>    use Path::IsDev is_dev =&gt; { set =&gt; 'Basic' };
    use Path::IsDev is_dev =&gt; { set =&gt; 'SomeOtherSet' , -as =&gt; 'is_dev_other' };
</pre> <h3>Overriding the default set</h3>
<p>If for whatever reason the &quot;Basic&quot; set is insufficient, or if it false positives on your system for some reason, the &quot;default&quot; set can be overridden.</p>

<pre>    export PATH_ISDEV_DEFAULT_SET=&quot;SomeOtherSet&quot;
    ...
    use Path::IsDev qw( is_dev );
    is_dev('/some/path') # uses SomeOtherSet
</pre>
<p>Though this will only take priority in the event the set is not specified during &quot;import&quot;</p>
<p>If this poses a security concern for the user, then this security hole can be eliminated by declaring the set you want in code:</p>

<pre>    export PATH_ISDEV_DEFAULT_SET=&quot;SomeOtherSet&quot;
    ...
    use Path::IsDev  is_dev =&gt; { set =&gt; 'Basic' };
    is_dev('/some/path') # uses Basic, regardless of ENV
</pre> <h2>SECURITY</h2>
<p>Its conceivable, than an evil user could construct an evil set, containing arbitrary and vulnerable code, and possibly stash that evil set in a poorly secured privileged users @INC</p>
<p>And if they managed to achieve that, if they could poison the privileged users %ENV, they could trick the privileged user into executing arbitrary code.</p>
<p>Though granted, if you can do either of those 2 things, you're probably security vulnerable anyway, and granted, if you could do either of those 2 things you could do much more evil things by the following:</p>

<pre>    export PERL5OPT=&quot;-MEvil::Module&quot;
</pre>
<p>So with that in understanding, saying this modules default utility is &quot;insecure&quot; is mostly a bogus argument.</p>
<p>And to that effect, this module does nothing to &quot;lock down&quot; that mechanism, and this module encourages you to <b>NOT</b> force a set, unless you <b>NEED</b> to, and strongly suggests that forcing a set for the purpose of security will achieve no real improvement in security, while simultaneously reducing utility.</p> <h2>AUTHOR</h2>
<p>Kent Fredric &lt;kentnl@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Kent Fredric &lt;kentfredric@gmail.com&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
