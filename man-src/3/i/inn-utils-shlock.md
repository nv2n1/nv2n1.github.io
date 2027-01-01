---
title: "INN::Utils::Shlock(3)"
name: "inn-utils-shlock"
section: "3"
letter: "i"
url: "/docs/linux/man/3-inn-utils-shlock/"
description: "INN::Utils::Shlock – Wrapper around the shlock program"
---

<p>INN::Utils::Shlock – Wrapper around the shlock program</p> <h2>DESCRIPTION</h2>
<p>This Perl module wraps the shlock(8) program so that it can easily be used. Calling <b>shlock</b> is more portable than using <a href="/docs/linux/man/2-flock/">flock</a>(2) and its corresponding Perl function because this function does not work as expected on all existing systems.</p>
<p>See the shlock(8) documentation for more information.</p>
<p>Using INN::Utils::Shlock is straight-forward:</p>

<pre>    use lib '&lt;pathnews&gt;/lib/perl';
    use INN::Utils::Shlock;
    my $lockfile = &quot;myprogram.LOCK&quot;;
    # Acquire a lock.
    INN::Utils::Shlock::lock($lockfile);
    # Do whatever you want.  The lock prevents concurrent accesses.
    # Unlock.
    INN::Utils::Shlock::unlock($lockfile);
</pre>
<p>These two functions return &quot;1&quot; on success, &quot;0&quot; on failure. For example, the success of (un)locking can be checked as:</p>

<pre>    INN::Utils::Shlock::lock($lockfile)
        or die &quot;cannot create lock file&quot;;
</pre>
<p>or:</p>

<pre>    if (! INN::Utils::Shlock::lock($lockfile, 4)) {
        die &quot;giving up after 4 attempts to create lock file&quot;;
    }
</pre>
<p>Instead of calling &quot;unlock(<i>lockfile</i>)&quot;, the &quot;releaselocks()&quot; function can be called. It removes any leftover locks, which is useful when several different locks are used. Another possible use is to call it in an END code block:</p>

<pre>    END {
        # In case we bail out, while holding a lock.
        INN::Utils::Shlock::releaselocks();
    }
</pre> <h2>INTERFACE</h2>
<dl> 
<dt>lock(<i>lockfile</i>)</dt> 
<dd>Tries to create a lock file named <i>lockfile</i>. <p>This function returns &quot;1&quot; on success, &quot;0&quot; on failure.</p> </dd> 
<dt>lock(<i>lockfile</i>, <i>tries</i>)</dt> 
<dd>Tries to create a lock file named <i>lockfile</i>. If it fails, locking attempts are repeated once every 2 seconds for at most <i>tries</i> times (including the first unsuccessful attempt). <p>This function returns &quot;1&quot; on success, &quot;0&quot; on failure.</p> </dd> 
<dt>lock(<i>lockfile</i>, <i>tries</i>, <i>delay</i>)</dt> 
<dd>Tries to create a lock file named <i>lockfile</i>. If it fails, locking attempts are repeated once every <i>delay</i> seconds for at most <i>tries</i> times (including the first unsuccessful attempt). <p>Note that &quot;lock(<i>lockfile</i>)&quot; is equivalent to &quot;lock(<i>lockfile</i>, 1, 2)&quot;.</p> <p>This function returns &quot;1&quot; on success, &quot;0&quot; on failure.</p> </dd> 
<dt>releaselocks()</dt> 
<dd>Removes all the lock files previously created by calling the &quot;lock(<i>lockfile</i>)&quot; function. <p>This function returns the number of removed lock files.</p> </dd> 
<dt>unlock(<i>lockfile</i>)</dt> 
<dd>Removes the file named <i>lockfile</i>. <p>This function returns &quot;1&quot; on success, &quot;0&quot; on failure.</p> </dd>
</dl> <h2>HISTORY</h2>
<p>Documentation and Perl module written by Julien Élie for InterNetNews.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-perl/">perl</a>(1), shlock(8).</p>
