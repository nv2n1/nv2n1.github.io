---
title: "Apache2::SizeLimit(3)"
name: "apache2-sizelimit"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache2-sizelimit/"
description: "Apache2::SizeLimit – Because size does matter."
---

<p>Apache2::SizeLimit – Because size does matter.</p> <h2>SYNOPSIS</h2>
<pre><code>    PerlLoadModule Apache2::SizeLimit
    &lt;Perl&gt;
     Apache2::SizeLimit-&gt;set_max_process_size(150_000);   # Max size in KB
     Apache2::SizeLimit-&gt;set_min_shared_size(10_000);     # Min share in KB
     Apache2::SizeLimit-&gt;set_max_unshared_size(120_000);  # Max unshared size in KB
    &lt;/Perl&gt;
    PerlCleanupHandler Apache2::SizeLimit</code></pre><h2>DESCRIPTION</h2>
<p>******************************** NOTICE *******************</p>

<pre>    This version is only for httpd 2.x and mod_perl 2.x
    series.
    For httpd 1.3.x / mod_perl 1.x Apache::SizeLimit 
    documentation please read the perldoc in 
    lib/Apache/SizeLimit.pm
</pre>
<p>******************************** NOTICE *******************</p>
<p>This module allows you to kill off Apache httpd processes if they grow too large. You can make the decision to kill a process based on its overall size, by setting a minimum limit on shared memory, or a maximum on unshared memory.</p>
<p>You can set limits for each of these sizes, and if any limit is exceeded, the process will be killed.</p>
<p>You can also limit the frequency that these sizes are checked so that this module only checks every N requests.</p>
<p>This module is highly platform dependent, please read the &quot;PER-PLATFORM BEHAVIOR&quot; section for details. It is possible that this module simply does not support your platform.</p> <h2>API</h2>
<p>You can set set the size limits from a Perl module or script loaded by Apache by calling the appropriate class method on &quot;Apache2::SizeLimit&quot;:</p>
<ul> <li>Apache2::SizeLimit-&gt;set_max_process_size($size) <p>This sets the maximum size of the process, including both shared and unshared memory.</p> </li> <li>Apache2::SizeLimit-&gt;set_max_unshared_size($size) <p>This sets the maximum amount of <i>unshared</i> memory the process can use.</p> </li> <li>Apache2::SizeLimit-&gt;set_min_shared_size($size) <p>This sets the minimum amount of shared memory the process must have.</p> </li>
</ul>
<p>The two methods related to shared memory size are effectively a no-op if the module cannot determine the shared memory size for your platform. See &quot;PER-PLATFORM BEHAVIOR&quot; for more details.</p> <h3>Running the <b>handler()</b></h3>
<p>There are several ways to make this module actually run the code to kill a process.</p>
<p>The simplest is to make &quot;Apache2::SizeLimit&quot; a &quot;PerlCleanupHandler&quot; in your Apache config:</p>

<pre>    PerlCleanupHandler Apache2::SizeLimit
</pre>
<p>This will ensure that &quot;Apache2::SizeLimit-&gt;handler()&quot; is run for all requests.</p>
<p>If you want to combine this module with a cleanup handler of your own, make sure that &quot;Apache2::SizeLimit&quot; is the last handler run:</p>

<pre>    PerlCleanupHandler  Apache2::SizeLimit My::CleanupHandler
</pre>
<p>Remember, mod_perl will run stacked handlers from right to left, as they're defined in your configuration.</p>
<p>If you have some cleanup code you need to run, but stacked handlers aren't appropriate for your setup, you can also explicitly call the &quot;Apache2::SizeLimit-&gt;handler()&quot; function from your own cleanup handler:</p>

<pre>    package My::CleanupHandler
    sub handler {
        my $r = shift;
        # Causes File::Temp to remove any temp dirs created during the
        # request
        File::Temp::cleanup();
        return Apache2::SizeLimit-&gt;handler($r);
    }
</pre>
<dl> 
<dt>•</dt> 
<dd>Apache2::SizeLimit-&gt;add_cleanup_handler($r) <p>You can call this method inside a request to run &quot;Apache2::SizeLimit&quot;'s handler() method for just that request. It's safe to call this method repeatedly -- the cleanup will only be run once per request.</p> </dd>
</dl> <h3>Checking Every N Requests</h3>
<p>Since checking the process size can take a few system calls on some platforms (e.g. linux), you may not want to check the process size for every request.</p>
<dl> 
<dt>•</dt> 
<dd>Apache2::SizeLimit-&gt;set_check_interval($interval) <p>Calling this causes &quot;Apache2::SizeLimit&quot; to only check the process size every $interval requests. If you want this to affect all processes, make sure to call this during server startup.</p> </dd>
</dl> <h2>SHARED MEMORY OPTIONS</h2>
<p>In addition to simply checking the total size of a process, this module can factor in how much of the memory used by the process is actually being shared by copy-on-write. If you don't understand how memory is shared in this way, take a look at the mod_perl docs at http://perl.apache.org/docs/.</p>
<p>You can take advantage of the shared memory information by setting a minimum shared size and/or a maximum unshared size. Experience on one heavily trafficked mod_perl site showed that setting maximum unshared size and leaving the others unset is the most effective policy. This is because it only kills off processes that are truly using too much physical RAM, allowing most processes to live longer and reducing the process churn rate.</p> <h2>PER-PLATFORM BEHAVIOR</h2>
<p>This module is highly platform dependent, since finding the size of a process is different for each OS, and some platforms may not be supported. In particular, the limits on minimum shared memory and maximum shared memory are currently only supported on Linux and BSD. If you can contribute support for another OS, patches are very welcome.</p>
<p>Currently supported OSes:</p> <h3>linux</h3>
<p>For linux we read the process size out of <i>/proc/self/statm</i>. If you are worried about performance, you can consider using &quot;Apache2::SizeLimit-&gt;set_check_interval()&quot; to reduce how often this read happens.</p> <h3>solaris 2.6 and above</h3>
<p>For solaris we simply retrieve the size of <i>/proc/self/as</i>, which contains the address-space image of the process, and convert to KB. Shared memory calculations are not supported.</p>
<p>NOTE: This is only known to work for solaris 2.6 and above. Evidently the <i>/proc</i> filesystem has changed between 2.5.1 and 2.6. Can anyone confirm or deny?</p> <h3>BSD (and OSX)</h3>
<p>Uses BSD::Resource::getrusage() to determine process size. This is pretty efficient (a lot more efficient than reading it from the <i>/proc</i> fs anyway).</p>
<p>According to recent tests on OSX (July, 2006), &quot;BSD::Resource&quot; simply reports zero for process and shared size on that platform, so OSX is not supported by &quot;Apache2::SizeLimit&quot;.</p> <h3>AIX?</h3>
<p>Uses BSD::Resource::getrusage() to determine process size. Not sure if the shared memory calculations will work or not. AIX users?</p> <h3>Win32</h3>
<p>Uses &quot;Win32::API&quot; to access process memory information. &quot;Win32::API&quot; can be installed under ActiveState perl using the supplied ppm utility.</p> <h3>Everything Else</h3>
<p>If your platform is not supported, then please send a patch to check the process size. The more portable/efficient/correct the solution the better, of course.</p> <h2>ABOUT THIS MODULE</h2>
<p>This module was written in response to questions on the mod_perl mailing list on how to tell the httpd process to exit if it gets too big.</p>
<p>Actually, there are two big reasons your httpd children will grow. First, your code could have a bug that causes the process to increase in size very quickly. Second, you could just be doing operations that require a lot of memory for each request. Since Perl does not give memory back to the system after using it, the process size can grow quite large.</p>
<p>This module will not really help you with the first problem. For that you should probably look into &quot;Apache::Resource&quot; or some other means of setting a limit on the data size of your program. BSD-ish systems have setrlimit(), which will kill your memory gobbling processes. However, it is a little violent, terminating your process in mid-request.</p>
<p>This module attempts to solve the second situation, where your process slowly grows over time. It checks memory usage after every request, and if it exceeds a threshold, exits gracefully.</p>
<p>By using this module, you should be able to discontinue using the Apache configuration directive <b>MaxRequestsPerChild</b>, although for some folks, using both in combination does the job.</p> <h2>DEPRECATED APIS</h2>
<p>Previous versions of this module documented three globals for defining memory size limits:</p>
<ul> <li>$Apache2::SizeLimit::MAX_PROCESS_SIZE</li> <li>$Apache2::SizeLimit::MIN_SHARE_SIZE</li> <li>$Apache2::SizeLimit::MAX_UNSHARED_SIZE</li> <li>$Apache2::SizeLimit::CHECK_EVERY_N_REQUESTS</li>
</ul>
<p>Direct use of these globals is deprecated, but will continue to work for the foreseeable future.</p>
<p>It also documented three functions for use from registry scripts:</p>
<ul> <li><b>Apache2::SizeLimit::setmax()</b></li> <li><b>Apache2::SizeLimit::setmin()</b></li> <li><b>Apache2::SizeLimit::setmax_unshared()</b></li>
</ul>
<p>Besides setting the appropriate limit, these functions <i>also</i> add a cleanup handler to the current request. In the 2.x series of mod_perl to use the deprecated functions, you must set PerlOptions +GlobalRequest accordingly.</p> <h2>SUPPORT</h2>
<p>The Apache-SizeLimit project is co-maintained by several developers, who take turns at making CPAN releases. Therefore you may find several CPAN directories containing Apache-SizeLimit releases. The best way to find the latest release is to use http://search.cpan.org/.</p>
<p>If you have a question or you want to submit a bug report or make a contribution, please do not email individual authors, but send an email to the modperl &lt;at&gt; perl.apache.org mailing list. This list is moderated, so unless you are subscribed to it, your message will have to be approved first by a moderator. Therefore please allow some time (up to a few days) for your post to propagate to the list.</p> <h2>AUTHOR</h2>
<p>Doug Bagley &lt;doug+modperl@bagley.org&gt;, channeling Procrustes.</p>
<p>Brian Moseley &lt;ix@maz.org&gt;: Solaris 2.6 support</p>
<p>Doug Steinwand and Perrin Harkins &lt;perrin@elem.com&gt;: added support for shared memory and additional diagnostic info</p>
<p>Matt Phillips &lt;mphillips@virage.com&gt; and Mohamed Hendawi &lt;mhendawi@virage.com&gt;: Win32 support</p>
<p>Dave Rolsky &lt;autarch@urth.org&gt;, maintenance and fixes outside of mod_perl tree (0.9+).</p>
