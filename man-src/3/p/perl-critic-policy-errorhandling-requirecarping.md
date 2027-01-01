---
title: "Perl::Critic::Policy::ErrorHandling::RequireCarping(3)"
name: "perl-critic-policy-errorhandling-requirecarping"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-errorhandling-requirecarping/"
description: "Perl::Critic::Policy::ErrorHandling::RequireCarping – Use functions from Carp instead of \"warn\" or \"die\"."
---

<p>Perl::Critic::Policy::ErrorHandling::RequireCarping – Use functions from Carp instead of &quot;warn&quot; or &quot;die&quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>The &quot;die&quot; and &quot;warn&quot; functions both report the file and line number where the exception occurred. But if someone else is using your subroutine, they usually don't care where <b>your</b> code blew up. Instead, they want to know where <b>their</b> code invoked the subroutine. The Carp module provides alternative methods that report the exception from the caller's file and line number.</p>
<p>By default, this policy will not complain about &quot;die&quot; or &quot;warn&quot;, if it can determine that the message will always result in a terminal newline. Since perl suppresses file names and line numbers in this situation, it is assumed that no stack traces are desired either and none of the Carp functions are necessary.</p>

<pre>    die &quot;oops&quot; if $explosion;             #not ok
    warn &quot;Where? Where?!&quot; if $tiger;      #not ok
    open my $mouth, '&lt;', 'food'
        or die 'of starvation';           #not ok
    if (! $dentist_appointment) {
        warn &quot;You have bad breath!\n&quot;;    #ok
    }
    die &quot;$clock not set.\n&quot; if $no_time;  #ok
    my $message = &quot;$clock not set.\n&quot;;
    die $message if $no_time;             #not ok, not obvious
</pre> <h2>CONFIGURATION</h2>
<p>By default, this policy allows uses of &quot;die&quot; and &quot;warn&quot; ending in an explicit newline. If you give this policy an &quot;allow_messages_ending_with_newlines&quot; option in your <i>.perlcriticrc</i> with a false value, then this policy will prohibit such uses.</p>

<pre>    [ErrorHandling::RequireCarping]
    allow_messages_ending_with_newlines = 0
</pre>
<p>If you give this policy an &quot;allow_in_main_unless_in_subroutine&quot; option in your <i>.perlcriticrc</i> with a true value, then this policy will allow &quot;die&quot; and &quot;warn&quot; in name space main:: unless they appear in a subroutine, even if they do not end in an explicit newline.</p>

<pre>    [ErrorHandling::RequireCarping]
    allow_in_main_unless_in_subroutine = 1
</pre> <h2>BUGS</h2>
<p>Should allow &quot;die&quot; when it is obvious that the &quot;message&quot; is a reference.</p> <h2>SEE ALSO</h2>
<p>Carp::Always</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2023 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
