---
title: "Perl::Critic::Policy::BuiltinFunctions::ProhibitShiftRef(3)"
name: "perl-critic-policy-builtinfunctions-prohibitshiftref"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-builtinfunctions-prohibitshiftref/"
description: "Perl::Critic::Policy::BuiltinFunctions::ProhibitShiftRef – Prohibit \"\\shift\" in code"
---

<p>Perl::Critic::Policy::BuiltinFunctions::ProhibitShiftRef – Prohibit &quot;\shift&quot; in code</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Prohibit the use of &quot;\shift&quot;, as it is associated with bugs in Perl and its modules.</p> <h3>Background</h3>
<p>Often, &quot;\shift&quot; is used to create references that act much like an alias. By creating an &quot;alias&quot; that is named, the code becomes more readable. For example,</p>

<pre>    sub routine {
        my $longstring = \shift;
        print $$longstring;
    }
</pre>
<p>is more readable than</p>

<pre>    sub routine {
        print $_[0];    # longstring
    }
</pre>
<p>Unfortunately, this added readability brings with it new and exciting issues, detailed in the next section.</p> <h3>Problems with &quot;\shift&quot;</h3>
<p>By avoiding &quot;\shift&quot;, several issues in Perl can be averted, including:</p>
<dl> 
<dt>Memory leak since Perl 5.22</dt> 
<dd>Issue #126676 was introduced in Perl 5.21.4 and is triggered when &quot;\shift&quot; is used. The bug has not been resolved as of Perl 5.28. <p>In short, the bug causes the ref counter for the aliased variable to be incremented when running the subroutine, but it is not subsequently decremented after the subroutine returns. In addition to leaking memory, this issue can also delay the cleanup of objects until Global Destruction, which can cause further issues.</p> <p>For more information, see &lt;https://rt.perl.org/Public/Bug/Display.html?id=126676&gt;.</p> </dd> 
<dt>Devel::Cover crashes</dt> 
<dd>A separate, longstanding issue in Devel::Cover (since at least 1.21), causes test code to segfault occasionally. This prevents the coverage data from being written out, resulting in bad metrics. <p>The bug itself isn't actually caused by &quot;\shift&quot;, instead it shows up in code like the following:</p>  <pre>    sub myopen {
        open ${ \$_[0] }, &quot;&gt;test&quot;;
    }
    </pre> <p>However, this code would rarely be seen in production. It would more likely manifest with &quot;\shift&quot;, as it does below:</p>  <pre>    sub myopen {
        my $fh = \shift;
        open $$fh, &quot;&gt;test&quot;;
    }
    </pre> <p>So while &quot;\shift&quot; isn't the cause, it's often associated with the problem.</p> <p>For more information, see &lt;https://github.com/pjcj/Devel--Cover/issues/125&gt;.</p> </dd>
</dl> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>SEE ALSO</h2>
<p>&lt;https://rt.perl.org/Public/Bug/Display.html?id=126676&gt;</p>
<p>&lt;https://github.com/pjcj/Devel--Cover/issues/125&gt;</p> <h2>AUTHOR</h2>
<p>Chris Lindee &lt;chris.lindee@cpanel.net&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2018 cPanel, L.L.C.</p>
<p>All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
