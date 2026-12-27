---
title: "privoxy-regression-test(1)"
name: "privoxy-regression-test"
section: "1"
letter: "p"
url: "/docs/linux/man/1-privoxy-regression-test/"
description: "privoxy-regression-test – A regression test \"framework\" for Privoxy."
---

<p>privoxy-regression-test – A regression test &quot;framework&quot; for Privoxy.</p> <h2>SYNOPSIS</h2>
<pre><code>privoxy-regression-test [--check-bad-ssl] [--curl curl] [--debug bitmask] [--forks forks] [--fuzzer-feeding] [--fuzzer-feeding] [--help] [--level level] [--local-test-file testfile] [--loops count] [--max-level max-level] [--max-time max-time] [--min-level min-level] --privoxy-address proxy-address --privoxy-cgi-prefix cgi-prefix [--retries retries] [--test-number test-number] [--show-skipped-tests] [--sleep-time seconds] [--verbose] [--version]</code></pre><h2>DESCRIPTION</h2>
<p>Privoxy-Regression-Test is supposed to one day become a regression test suite for Privoxy. It's not quite there yet, however, and can currently only test header actions, check the returned status code for requests to arbitrary URLs and verify which actions are applied to them.</p>
<p>Client header actions are tested by requesting <b>http://p.p/show-request</b> and checking whether or not Privoxy modified the original request as expected.</p>
<p>The original request contains both the header the action-to-be-tested acts upon and an additional tagger-triggering header that enables the action to test.</p>
<p>Applied actions are checked through <b>http://p.p/show-url-info</b>.</p> <h2>CONFIGURATION FILE SYNTAX</h2>
<p>Privoxy-Regression-Test's configuration is embedded in Privoxy action files and loaded through Privoxy's web interface.</p>
<p>It makes testing a Privoxy version running on a remote system easier and should prevent you from updating your tests without updating Privoxy's configuration accordingly.</p>
<p>A client-header-action test section looks like this:</p>

<pre>    # Set Header    = Referer: http://www.example.org.zwiebelsuppe.exit/
    # Expect Header = Referer: http://www.example.org/
    {+client-header-filter{hide-tor-exit-notation} -hide-referer}
    TAG:^client-header-filter\{hide-tor-exit-notation\}$
</pre>
<p>The example above causes Privoxy-Regression-Test to set the header <b>Referer: http://www.example.org.zwiebelsuppe.exit/</b> and to expect it to be modified to <b>Referer: http://www.example.org/</b>.</p>
<p>When testing this section, Privoxy-Regression-Test will set the header <b>X-Privoxy-Control: client-header-filter{hide-tor-exit-notation}</b> causing the <b>privoxy-control</b> tagger to create the tag <b>client-header-filter{hide-tor-exit-notation}</b> which will finally cause Privoxy to enable the action section.</p>
<p>Note that the actions itself are only used by Privoxy, Privoxy-Regression-Test ignores them and will be happy as long as the expectations are satisfied.</p>
<p>A fetch test looks like this:</p>

<pre>    # Fetch Test = http://p.p/user-manual
    # Expect Status Code = 302
</pre>
<p>It tells Privoxy-Regression-Test to request <b>http://p.p/user-manual</b> and to expect a response with the HTTP status code <b>302</b>. Obviously that's not a very thorough test and mainly useful to get some code coverage for Valgrind or to verify that the templates are installed correctly.</p>
<p>If you want to test CGI pages that require a trusted referer, you can use:</p>

<pre>    # Trusted CGI Request = http://p.p/edit-actions
</pre>
<p>It works like ordinary fetch tests, but sets the referer header to a trusted value.</p>
<p>If no explicit status code expectation is set, <b>200</b> is used.</p>
<p>To verify that a URL is blocked, use:</p>

<pre>    # Blocked URL = http://www.example.com/blocked
</pre>
<p>To verify that a specific set of actions is applied to an URL, use:</p>

<pre>    # Sticky Actions = +block{foo} +handle-as-empty-document -handle-as-image
    # URL = http://www.example.org/my-first-url
</pre>
<p>The sticky actions will be checked for all URLs below it until the next sticky actions directive.</p>
<p>To verify that requests for a URL get redirected, use:</p>

<pre>    # Redirected URL = http://www.example.com/redirect-me
    # Redirect Destination = http://www.example.org/redirected
</pre>
<p>To skip a test, add the following line:</p>

<pre>    # Ignore = Yes
</pre>
<p>The difference between a skipped test and a removed one is that removing a test affects the numbers of the following tests, while a skipped test is still loaded and thus keeps the test numbers unchanged.</p>
<p>Sometimes user modifications intentionally conflict with tests in the default configuration and thus cause test failures. Adding the Ignore directive to the failing tests works but is inconvenient as the directive is likely to get lost with the next update.</p>
<p>Overwrite conditions are an alternative and can be added in any action file as long as the come after the test that is expected to fail. They cause all previous tests that match the condition to be skipped.</p>
<p>It is recommended to put the overwrite condition below the custom Privoxy section that causes the expected test failure and before the custom test that verifies that tests the now expected behaviour. Example:</p>

<pre>    # The following section is expected to overwrite a section in
    # default.action, whose effect is being tested. Thus also disable
    # the test that is now expected to fail and add a new one.
    #
    {+block{Facebook makes Firefox even more unstable. Do not want.}}
    # Overwrite condition = http://apps.facebook.com/onthefarm/track.php?creative=&amp;cat=friendvisit&amp;subcat=weeds&amp;key=a789a971dc687bee4c20c044834fabdd&amp;next=index.php%3Fref%3Dnotif%26visitId%3D898835505
    # Blocked URL = http://apps.facebook.com/
    .facebook./
</pre> <h2>TEST LEVELS</h2>
<p>All tests have test levels to let the user control which ones to execute (see <i>OPTIONS</i> below). Test levels are either set with the <b>Level</b> directive, or implicitly through the test type.</p>
<p>Redirect tests default to level 108, block tests to level 7, fetch tests to level 6, &quot;Sticky Actions&quot; tests default to level 5, tests for trusted CGI requests to level 3 and client-header-action tests to level 1.</p>
<p>The current redirect test level is above the default max-level value as failed tests will result in outgoing connections. Use the <b>--max-level</b> option to run them as well.</p>
<p>The &quot;Default level offset&quot; directive can be used to change the default level by a given value. This directive affects all tests located after it until the end of the file or a another &quot;Default level offset&quot; directive is reached. The purpose of this directive is to make it more convenient to skip similar tests in a given file without having to remove or disable the tests completely.</p> <h2>OPTIONS</h2>
<p><b>--check-bad-ssl</b> Instead of running the regression tests as described above, request pages from badssl.com with bad certificates to verify that Privoxy is detecting the certificate issues. Only works if Privoxy has been compiled with FEATURE_HTTPS_INSPECTION, has been configured properly and can reach the Internet.</p>
<p><b>--curl curl</b> Use a non-default curl binary.</p>
<p><b>--debug bitmask</b> Add the bitmask provided as integer to the debug settings.</p>
<p><b>--forks forks</b> Number of forks to start before executing the regression tests. This is mainly useful for stress-testing.</p>
<p><b>--fuzzer-address</b> Listening address used when executing the regression tests. Useful to make sure that the requests to load the regression tests don't fail due to fuzzing.</p>
<p><b>--fuzzer-feeding</b> Ignore some errors that would otherwise cause Privoxy-Regression-Test to abort the test because they shouldn't happen in normal operation. This option is intended to be used if Privoxy-Regression-Test is only used to feed a fuzzer in which case there's a high chance that Privoxy gets an invalid request and returns an error message.</p>
<p><b>--help</b> Shows available command line options.</p>
<p><b>--header-fuzzing</b> Modifies linear white space in headers in a way that should not affect the test result.</p>
<p><b>--level level</b> Only execute tests with the specified <b>level</b>.</p>
<p><b>--local-test-file test-file</b> Do not get the tests through Privoxy's web interface, but use a single local file. Not recommended for testing Privoxy, but can be useful to &quot;misappropriate&quot; Privoxy-Regression-Test to test other stuff, like webserver configurations.</p>
<p><b>--loop count</b> Loop through the regression tests <b>count</b> times. Useful to feed a fuzzer, or when doing stress tests with several Privoxy-Regression-Test instances running at the same time.</p>
<p><b>--max-level max-level</b> Only execute tests with a <b>level</b> below or equal to the numerical <b>max-level</b>.</p>
<p><b>--max-time max-time</b> Give Privoxy <b>max-time</b> seconds to return data. Increasing the default may make sense when Privoxy is run through Valgrind, decreasing the default may make sense when Privoxy-Regression-Test is used to feed a fuzzer.</p>
<p><b>--min-level min-level</b> Only execute tests with a <b>level</b> above or equal to the numerical <b>min-level</b>. If the <b>min-level</b> is larger than the <b>max-level</b>, the <b>max-level</b> is set to the <b>min-level</b>.</p>
<p><b>--privoxy-address proxy-address</b> Privoxy's listening address. If it's not set, the value of the environment variable http_proxy will be used unless the variable isn't set in which case http://127.0.0.1:8118/ will be used. <b>proxy-address</b> has to be specified in http_proxy syntax.</p>
<p><b>--privoxy-cgi-prefix privoxy-cgi-prefix</b> The prefix to use when building URLs that are supposed to reach Privoxy's CGI interface. If it's not set, <b>http://p.p/</b> is used, which is supposed to work with the default Privoxy configuration. If Privoxy has been built with <b>FEATURE_HTTPS_INSPECTION</b> enabled, and if https inspection is activated with the <b>+https-inspection</b> action, this option can be used with <b>https://p.p/</b> provided the system running Privoxy-Regression-Test has been configured to trust the certificate used by Privoxy. Note that there are currently two tests in the official <b>regression-tests.action</b> file that are expected to fail when using a <b>privoxy-cgi-prefix</b> with <b>https://</b> and aren't automatically skipped.</p>
<p><b>--retries retries</b> Retry <b>retries</b> times.</p>
<p><b>--test-number test-number</b> Only run the test with the specified number.</p>
<p><b>--show-skipped-tests</b> Log skipped tests even if verbose mode is off.</p>
<p><b>--shuffle-tests</b> Shuffle test sections and their tests before executing them. When combined with <b>--forks</b>, this can increase the chances of detecting race conditions. Of course some problems are easier to detect without this option.</p>
<p><b>--sleep-time seconds</b> Wait <b>seconds</b> between tests. Useful when debugging issues with systems that don't log with millisecond precision.</p>
<p><b>--verbose</b> Log successful tests as well. By default only the failures are logged.</p>
<p><b>--version</b> Print version and exit.</p>
<p>The second dash is optional, options can be shortened, as long as there are no ambiguities.</p> <h2>PRIVOXY CONFIGURATION</h2>
<p>Privoxy-Regression-Test is shipped with <b>regression-tests.action</b> which aims to test all official client-header modifying actions and can be used to verify that the templates and the user manual files are installed correctly.</p>
<p>To use it, it has to be copied in Privoxy's configuration directory, and afterwards referenced in Privoxy's configuration file with the line:</p>

<pre>    actionsfile regression-tests.action
</pre>
<p>In general, its tests are supposed to work without changing any other action files, unless you already added lots of taggers yourself. If you are using taggers that cause problems, you might have to temporary disable them for Privoxy's CGI pages.</p>
<p>Some of the regression tests rely on Privoxy features that may be disabled in your configuration. Tests with a level below 7 are supposed to work with all Privoxy configurations (provided you didn't build with FEATURE_GRACEFUL_TERMINATION).</p>
<p>Tests with level 9 require Privoxy to deliver the User Manual, tests with level 12 require the CGI editor to be enabled.</p> <h2>CAVEATS</h2>
<p>Expect the configuration file syntax to change with future releases.</p> <h2>LIMITATIONS</h2>
<p>As Privoxy's <b>show-request</b> page only shows client headers, Privoxy-Regression-Test can't use it to test Privoxy actions that modify server headers.</p>
<p>As Privoxy-Regression-Test relies on Privoxy's tag feature to control the actions to test, it currently only works with Privoxy 3.0.7 or later.</p>
<p>At the moment Privoxy-Regression-Test fetches Privoxy's configuration page through <i><a href="/docs/linux/man/1-curl/">curl</a></i>(1), therefore you have to have <i>curl</i> installed, otherwise you won't be able to run Privoxy-Regression-Test in a meaningful way.</p> <h2>SEE ALSO</h2>
<p><b>privoxy</b>(8) <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Fabian Keil &lt;fk@fabiankeil.de&gt;</p>
