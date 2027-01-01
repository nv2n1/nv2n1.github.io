---
title: "Parse::Distname(3)"
name: "parse-distname"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-distname/"
description: "Parse::Distname – parse a distribution name"
---

<p>Parse::Distname – parse a distribution name</p> <h2>SYNOPSIS</h2>
<pre><code>    use Parse::Distname 'parse_distname';
    my $info = parse_distname('ISHIGAKI/Parse-Distname-0.01.tar.gz');
    
    # for compatibility with CPAN::DistnameInfo
    my $info_obj = Parse::Distname-&gt;new('ISHIGAKI/Parse-Distname-0.01.tar.gz');
    say $info_obj-&gt;dist; # Parse-Distname</code></pre><h2>DESCRIPTION</h2>
<p>Parse::Distname is yet another distribution name parser. It works almost the same as CPAN::DistnameInfo, but Parse::Distname takes a different approach. It tries to extract a version part of a distribution and treat the rest as a distribution name, contrary to CPAN::DistnameInfo which tries to define a name part and treat the rest as a version.</p>
<p>Because of this difference, when Parse::Distname parses a weird distribution name such as &quot;AUTHOR/v1.0.tar.gz&quot;, it says the name is empty and the version is &quot;v1.0&quot;, while CPAN::DistnameInfo says the name is &quot;v&quot; and the version is &quot;1.0&quot;. See test files in this distribution if you need more details. As of this writing, Parse::Distname returns a different result for about 200+ distributions among about 320000 BackPan distributions.</p> <h2>FUNCTION</h2>
<p>Parse::Distname exports one function &quot;parse_distname&quot; if requested. It returns a hash reference, with the following keys as of this writing:</p>
<dl> 
<dt>arg</dt> 
<dd>The path you passed to the function. If what you passed is some kind of an object (of Path::Tiny, for example), it's stringified.</dd> 
<dt>cpan_path</dt> 
<dd>A relative path to the distribution, whose base directory is assumed CPAN/authors/id/. If org_path doesn't contain a pause_id, the distribution is assumed to belong to LOCAL user. For example,  <pre>  say parse_distname('Dist-0.01.tar.gz')-&gt;{cpan_path};
  # L/LO/LOCAL/Dist-0.01.tar.gz
    </pre> <p>If you only gives a pause_id, parent directories are supplemented.</p>  <pre>  say parse_distname('ISHIGAKI/Dist-0.01.tar.gz')-&gt;{cpan_path};
  # I/IS/ISHIGAKI/Dist-0.01.tar.gz
    </pre> </dd> 
<dt>pause_id</dt> 
<dd>The pause_id of the distribution. Contrary to the above, this is empty if you don't give a pause_id.  <pre>  say parse_distname('Dist-0.01.tar.gz')-&gt;{pause_id};
  # (undef, not LOCAL)
    </pre> </dd> 
<dt>subdir</dt> 
<dd>A PAUSE distribution may be put into a subdirectory under the author directory. If the name contains such a subdirectory, it's kept here.  <pre>  say parse_distname('AUTHOR/sub/Dist-0.01.tar.gz')-&gt;{subdir};
  # sub
    </pre> <p>Perl 6 distributions are (almost) always put under Perl6/ subdirectory under each author's directory (with a few exceptions).</p> </dd> 
<dt>name_and_version</dt> 
<dd>The name and version of the distribution, without an extension and directory parts, which should not be empty as long as the distribution has an extension that PAUSE accepts.  <pre>  say parse_distname('AUTHOR/sub/Dist-0.01.tar.gz')-&gt;{name_and_version};
  # Dist-0.01
    </pre> </dd> 
<dt>name</dt> 
<dd>The name part of the distribution. This may be empty if no valid name is found  <pre>  say parse_distname('AUTHOR/sub/Dist-0.01.tar.gz')-&gt;{name};
  # Dist
  
  say parse_distname('AUTHOR/v0.1.tar.gz')-&gt;{name};
  # (empty)
    </pre> </dd> 
<dt>version</dt> 
<dd>The version part of the distribution. This also may be empty, and this may not always be a valid version, and may have a following part such as &quot;-TRIAL&quot;.  <pre>  say parse_distname('AUTHOR/Dist.tar.gz')-&gt;{version};
  # (undef)
  
  say parse_distname('AUTHOR/Dist-0.01-TRIAL.tar.gz')-&gt;{version};
  # 0.01-TRIAL
    </pre> </dd> 
<dt>version_number</dt> 
<dd>The first numerical part of the version. This also may be empty, and this may not always be a valid version.  <pre>  say parse_distname('AUTHOR/Dist-0.01-TRIAL.tar.gz')-&gt;{version_number};
  # 0.01
  
  say parse_distname('AUTHOR/Dist-0_0_1.tar.gz')-&gt;{version_number};
  # 0_0_1
    </pre> </dd> 
<dt>extension</dt> 
<dd>The extension of the distribution. If no valid extension is found, parse_distname returns false (undef).</dd> 
<dt>is_perl6</dt> 
<dd>For convenience, if subdir exists and it starts with Perl6/, this becomes true.</dd> 
<dt>is_dev</dt> 
<dd>If the version looks like &quot;\d+.\d+_\d+&quot;, or contains &quot;-TRIAL&quot;, this becomes true. PAUSE treats such a distribution as a developer's release and doesn't list it in its indices.</dd>
</dl> <h2>METHODS</h2>
<p>For compatibility with CPAN::DistnameInfo, Parse::Distname has the same methods/accessors, so you can use it as a drop-in replacement.</p>
<p>In addition, &quot;is_perl6&quot; and &quot;version_number&quot; are available.</p> <h2>SEE ALSO</h2>
<p>CPAN::DistnameInfo</p> <h2>AUTHOR</h2>
<p>Kenichi Ishigaki, &lt;ishigaki@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Kenichi Ishigaki.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
