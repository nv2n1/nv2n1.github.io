---
title: "File::chdir(3)"
name: "file-chdir"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-chdir/"
description: "File::chdir – a more sensible way to change directories"
---

<p>File::chdir – a more sensible way to change directories</p> <h2>VERSION</h2>
<p>version 0.1011</p> <h2>SYNOPSIS</h2>
<pre><code>  use File::chdir;
  $CWD = "/foo/bar";     # now in /foo/bar
  {
      local $CWD = "/moo/baz";  # now in /moo/baz
      ...
  }
  # still in /foo/bar!</code></pre><h2>DESCRIPTION</h2>
<p>Perl's chdir() has the unfortunate problem of being very, very, very global. If any part of your program calls chdir() or if any library you use calls chdir(), it changes the current working directory for the *whole* program.</p>
<p>This sucks.</p>
<p>File::chdir gives you an alternative, $CWD and @CWD. These two variables combine all the power of chdir(), File::Spec and Cwd.</p> <h2>$CWD</h2>
<p>Use the $CWD variable instead of chdir() and Cwd.</p>

<pre>    use File::chdir;
    $CWD = $dir;  # just like chdir($dir)!
    print $CWD;   # prints the current working directory
</pre>
<p>It can be localized, and it does the right thing.</p>

<pre>    $CWD = &quot;/foo&quot;;      # it's /foo out here.
    {
        local $CWD = &quot;/bar&quot;;  # /bar in here
    }
    # still /foo out here!
</pre>
<p>$CWD always returns the absolute path in the native form for the operating system.</p>
<p>$CWD and normal chdir() work together just fine.</p> <h2>@CWD</h2>
<p>@CWD represents the current working directory as an array, each directory in the path is an element of the array. This can often make the directory easier to manipulate, and you don't have to fumble with &quot;File::Spec-&gt;splitpath&quot; and &quot;File::Spec-&gt;catdir&quot; to make portable code.</p>

<pre>  # Similar to chdir(&quot;/usr/local/src/perl&quot;)
  @CWD = qw(usr local src perl);
</pre>
<p>pop, push, shift, unshift and splice all work. pop and push are probably the most useful.</p>

<pre>  pop @CWD;                 # same as chdir(File::Spec-&gt;updir)
  push @CWD, 'some_dir'     # same as chdir('some_dir')
</pre>
<p>@CWD and $CWD both work fine together.</p>
<p>*NOTE* Due to a perl bug you can't localize @CWD. See &quot;CAVEATS&quot; for a work around.</p> <h2>EXAMPLES</h2>
<p>(We omit the &quot;use File::chdir&quot; from these examples for terseness)</p>
<p>Here's $CWD instead of chdir():</p>

<pre>    $CWD = 'foo';           # chdir('foo')
</pre>
<p>and now instead of Cwd.</p>

<pre>    print $CWD;             # use Cwd;  print Cwd::abs_path
</pre>
<p>you can even do zsh style &quot;cd foo bar&quot;</p>

<pre>    $CWD = '/usr/local/foo';
    $CWD =~ s/usr/var/;
</pre>
<p>if you want to localize that, make sure you get the parens right</p>

<pre>    {
        (local $CWD) =~ s/usr/var/;
        ...
    }
</pre>
<p>It's most useful for writing polite subroutines which don't leave the program in some strange directory:</p>

<pre>    sub foo {
        local $CWD = 'some/other/dir';
        ...do your work...
    }
</pre>
<p>which is much simpler than the equivalent:</p>

<pre>    sub foo {
        use Cwd;
        my $orig_dir = Cwd::getcwd;
        chdir('some/other/dir');
        ...do your work...
        chdir($orig_dir);
    }
</pre>
<p>@CWD comes in handy when you want to start moving up and down the directory hierarchy in a cross-platform manner without having to use File::Spec.</p>

<pre>    pop @CWD;                   # chdir(File::Spec-&gt;updir);
    push @CWD, 'some', 'dir'    # chdir(File::Spec-&gt;catdir(qw(some dir)));
</pre>
<p>You can easily change your parent directory:</p>

<pre>    # chdir from /some/dir/bar/moo to /some/dir/foo/moo
    $CWD[-2] = 'foo';
</pre> <h2>CAVEATS</h2> <h3>&quot;local @CWD&quot; does not work.</h3>
<p>&quot;local @CWD&quot; will not localize @CWD. This is a bug in Perl, you can't localize tied arrays. As a work around localizing $CWD will effectively localize @CWD.</p>

<pre>    {
        local $CWD;
        pop @CWD;
        ...
    }
</pre> <h3>Assigning to @CWD calls chdir() for each element</h3>
<pre>    @CWD = qw/a b c d/;
</pre>
<p>Internally, Perl clears @CWD and assigns each element in turn. Thus, this code above will do this:</p>

<pre>    chdir 'a';
    chdir 'a/b';
    chdir 'a/b/c';
    chdir 'a/b/c/d';
</pre>
<p>Generally, avoid assigning to @CWD and just use push and pop instead.</p> <h3>Volumes not handled</h3>
<p>There is currently no way to change the current volume via File::chdir.</p> <h2>NOTES</h2>
<p>$CWD returns the current directory using native path separators, i.e. &quot;\&quot; on Win32. This ensures that $CWD will compare correctly with directories created using File::Spec. For example:</p>

<pre>    my $working_dir = File::Spec-&gt;catdir( $CWD, &quot;foo&quot; );
    $CWD = $working_dir;
    doing_stuff_might_chdir();
    is( $CWD, $working_dir, &quot;back to original working_dir?&quot; );
</pre>
<p>Deleting the last item of @CWD will act like a pop. Deleting from the middle will throw an exception.</p>

<pre>    delete @CWD[-1]; # OK
    delete @CWD[-2]; # Dies
</pre>
<p>What should %CWD do? Something with volumes?</p>

<pre>    # chdir to C:\Program Files\Sierra\Half Life ?
    $CWD{C} = '\\Program Files\\Sierra\\Half Life';
</pre> <h2>DIAGNOSTICS</h2>
<p>If an error is encountered when changing $CWD or @CWD, one of the following exceptions will be thrown:</p>
<p>* ~Can't delete except at the end of @CWD~ * ~Failed to change directory to '$dir'~</p> <h2>HISTORY</h2>
<p>Michael wanted &quot;local chdir&quot; to work. p5p didn't. But it wasn't over! Was it over when the Germans bombed Pearl Harbor? Hell, no!</p>
<p>Abigail and/or Bryan Warnock suggested the $CWD thing (Michael forgets which). They were right.</p>
<p>The chdir() override was eliminated in 0.04.</p>
<p>David became co-maintainer with 0.06_01 to fix some chronic Win32 path bugs.</p>
<p>As of 0.08, if changing $CWD or @CWD fails to change the directory, an error will be thrown.</p> <h2>SEE ALSO</h2>
<p>File::pushd, File::Spec, Cwd, &quot;chdir&quot; in perlfunc, &quot;Animal House&quot; &lt;http://www.imdb.com/title/tt0077975/quotes&gt;</p> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;https://github.com/dagolden/File-chdir/issues&gt;. You will be notified automatically of any progress on your issue.</p> <h3>Source Code</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;https://github.com/dagolden/File-chdir&gt;</p>

<pre>  git clone https://github.com/dagolden/File-chdir.git
</pre> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Michael G. Schwern &lt;schwern@pobox.com&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>David Golden &lt;xdg@xdg.me&gt;</li> <li>Joel Berger &lt;joel.a.berger@gmail.com&gt;</li> <li>Philippe Bruhat (BooK) &lt;book@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Michael G. Schwern and David Golden.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
