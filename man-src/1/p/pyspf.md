---
title: "pyspf(1)"
name: "pyspf"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pyspf/"
description: "pyspf – pure-Python SPF library"
---

<p>pyspf – pure-Python SPF library</p> <h2>VERSION</h2>
<p>2.0.9</p>
 <h2>DESCRIPTION</h2>
<p>SPF does email sender validation. For more information about SPF, please see http://www.openspf.org/</p>
<p>One incompatible change was introduced in version 1.7. Prior to version 1.7, connections from a local IP address (127...) would always return a Pass result. The special case was eliminated. Programs calling pySPF should not do SPF checks on locally submitted mail.</p>
<p>This SPF client is intended to be installed on the border MTA, checking if incoming SMTP clients are permitted to forward mail. The SPF check should be done during the MAIL FROM:&lt;...&gt; command.</p>
 <h2>USAGE</h2>
<p>There are multiple ways to use this package:</p>
<p> <br/> To check an incoming mail request: <br/> % pyspf [-v] {ip} {sender} {helo} <br/> % pyspf 69.55.226.139 tway@optsw.com mx1.wayforward.net</p>
<p> <br/> To test an SPF record: <br/> % pyspf [-v] &quot;v=spf1...&quot; {ip} {sender} {helo} <br/> % pyspf &quot;v=spf1 +mx +ip4:10.0.0.1 -all&quot; 10.0.0.1 tway@foo.com a</p>
<p> <br/> To fetch an SPF record: <br/> % pyspf {domain} <br/> % pyspf wayforward.net</p>
<p> <br/> To test this script (and to output this usage message): <br/> % pyspf</p>
<p>For instance, during an SMTP exchange from client 69.55.226.139:: <br/> S: 220 mail.example.com ESMTP Postfix <br/> C: EHLO mx1.wayforward.net <br/> S: 250-mail.example.com <br/> S: ... <br/> S: 250 8BITMIME <br/> C: MAIL FROM:&lt;terry@wayforward.net&gt;</p>
<p>Then the following command line would check if this is a valid sender: <br/> % pyspf 69.55.226.139 terry@wayforward.net mx1.wayforward.net <br/> ('pass', 250, 'sender SPF authorized')</p>
<p>Command line calls return RFC 4408 result codes, i.e. 'pass', 'fail', 'neutral', ´softfail, 'permerror', or 'temperror'.</p>
 <h2>RFC 4408/7208 TEST SUITE</h2>
<p>The package also installs the python-spf test driver and the current (as of the release date) YAML (Yet Another Markup Language) RFC 4408/7208 test definitions. As errors or improvements in the test definitions are approved, they are available from:</p>
<p>&lt;http://www.openspf.net/Test_Suite&gt;</p>
<p>To run the test suite, change the directory the test suite is installed in:</p>
<p>$ cd /usr/share/doc/python-spf</p>
<p>Uncompress testspf.py.gz, testspf.py.gz, and rfc4408-tests.yml.gz</p>
<p>and then run testspf.py:</p>
<p>$ python testspf.py (also works with python3)</p>
<p>The test suite supports multiple allowed results with a warning for a non-preferred result. For the current version, the expected results are:</p>
<p>WARN: spfonly in rfc4408-tests.yml, 4.4/1: fail preferred to none WARN: invalid-domain-long in rfc4408-tests.yml, ['4.3/1', '5/10/3']: permerror preferred to fail WARN: txttimeout in rfc4408-tests.yml, 4.4/1: fail preferred to temperror WARN: invalid-domain-empty-label in rfc4408-tests.yml, ['4.3/1', '5/10/3']: permerror preferred to fail WARN: exists-dnserr in rfc4408-tests.yml, 5.7/3: fail preferred to temperror WARN: spfoverride in rfc4408-tests.yml, 4.5/5: pass preferred to fail WARN: multitxt1 in rfc4408-tests.yml, 4.5/5: pass preferred to permerror WARN: mx-limit in rfc4408-tests.yml, 10.1/7: neutral preferred to permerror WARN: multispf2 in rfc4408-tests.yml, 4.5/6: permerror preferred to pass WARN: invalid-domain-long-via-macro in rfc4408-tests.yml, ['4.3/1', '5/10/3']: permerror preferred to fail</p>
<p>Due to the resolution of a number of ambiguities in the SPF specification in RFC 7208, there should be no warnings for the RFC 7208 portions of the test suite.</p>
 <h2>SEE ALSO</h2>
<p>RFC 7208, &lt;http://www.openspf.org&gt;</p>
 <h2>AUTHORS</h2>
<p>This version of <b>pyspf</b> was written by Terence Way &lt;terry-spf@wayforward.net&gt; and updated by Stuart Gathman &lt;stuart@bmsi.com&gt; and Scott Kitterman &lt;scott@kitterman.com&gt;.</p>
<p>This man-page was created by Scott Kitterman &lt;scott@kitterman.com&gt;.</p>
