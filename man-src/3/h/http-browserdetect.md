---
title: "HTTP::BrowserDetect(3)"
name: "http-browserdetect"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-browserdetect/"
description: "HTTP::BrowserDetect – Determine Web browser, version, and platform from an HTTP user agent string"
---

<p>HTTP::BrowserDetect – Determine Web browser, version, and platform from an HTTP user agent string</p> <h2>VERSION</h2>
<p>version 3.45</p> <h2>SYNOPSIS</h2>
<pre><code>    use HTTP::BrowserDetect ();
    my $user_agent_string
        = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_11_6) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/52.0.2743.116 Safari/537.36';
    my $ua = HTTP::BrowserDetect-&gt;new($user_agent_string);
    # Print general information
    print 'Browser: ' . $ua-&gt;browser_string . "\n" if $ua-&gt;browser_string;
    print 'Version: ' . $ua-&gt;browser_version . $ua-&gt;browser_beta . "\n" if $ua-&gt;browser_version;
    print 'OS: ' . $ua-&gt;os_string . "\n" if $ua-&gt;os_string;
    # Detect operating system
    if ( $ua-&gt;windows ) {
        if ( $ua-&gt;winnt ) {
            # do something
        }
        if ( $ua-&gt;win95 ) {
            # do something
        }
    }
    print "Mac\n" if $ua-&gt;macosx;
    # Detect browser vendor and version
    print "Safari\n" if $ua-&gt;safari;
    print "MSIE\n" if $ua-&gt;ie;
    print "Mobile\n" if $ua-&gt;mobile;
    if ( $ua-&gt;browser_major(4) ) {
        if ( $ua-&gt;browser_minor &gt; .5 ) {
            # ...;
        }
    }
    if ( $ua-&gt;browser_version &gt; 4.5 ) {
        # ...;
    }</code></pre><h2>DESCRIPTION</h2>
<p>The HTTP::BrowserDetect object does a number of tests on an HTTP user agent string. The results of these tests are available via methods of the object.</p>
<p>For an online demonstration of this module's parsing, you can check out &lt;https://www.browserdetect.org/&gt;</p>
<p>This module was originally based upon the JavaScript browser detection code available at &lt;http://www.mozilla.org/docs/web-developer/sniffer/browser_type.html&gt;.</p> <h2>CONSTRUCTOR AND STARTUP</h2> <h3><b>new()</b></h3>
<pre>    HTTP::BrowserDetect-&gt;new( $user_agent_string )
</pre>
<p>The constructor may be called with a user agent string specified. Otherwise, it will use the value specified by $ENV{'HTTP_USER_AGENT'}, which is set by the web server when calling a CGI script.</p>  <h2>Browser Information</h2> <h3><b>browser()</b></h3>
<p>Returns the browser, as one of the following values:</p>
<p>chrome, firefox, ie, opera, safari, adm, applecoremedia, blackberry, brave, browsex, dalvik, elinks, links, lynx, emacs, epiphany, galeon, konqueror, icab, lotusnotes, mosaic, mozilla, netfront, netscape, n3ds, dsi, obigo, polaris, pubsub, realplayer, seamonkey, silk, staroffice, ucbrowser, webtv, samsung</p>
<p>If the browser could not be identified (either because unrecognized or because it is a robot), returns &quot;undef&quot;.</p> <h3><b>browser_string()</b></h3>
<p>Returns a human formatted version of the browser name. These names are subject to change and are meant for display purposes. This may include information additional to what's in <b>browser()</b> (e.g. distinguishing Firefox from Iceweasel).</p>
<p>If the user agent could not be identified, or if it was identified as a robot instead, returns &quot;undef&quot;.</p> <h2>Browser Version</h2>
<p>Please note that that the <b>version()</b>, <b>major()</b> and <b>minor()</b> methods have been deprecated as of release 1.78 of this module. They should be replaced with <b>browser_version()</b>, <b>browser_major()</b>, <b>browser_minor()</b>, and <b>browser_beta()</b>.</p>
<p>The reasoning behind this is that <b>version()</b> method will, in the case of Safari, return the Safari/XXX numbers even when Version/XXX numbers are present in the UserAgent string (i.e. it will return incorrect versions for Safari in some cases).</p> <h3><b>browser_version()</b></h3>
<p>Returns the browser version (major and minor) as a string. For example, for Chrome 36.0.1985.67, this returns &quot;36.0&quot;.</p> <h3><b>browser_major()</b></h3>
<p>Returns the major part of the version as a string. For example, for Chrome 36.0.1985.67, this returns &quot;36&quot;.</p>
<p>Returns undef if no version information can be detected.</p> <h3><b>browser_minor()</b></h3>
<p>Returns the minor part of the version as a string. This includes the decimal point; for example, for Chrome 36.0.1985.67, this returns &quot;.0&quot;.</p>
<p>Returns undef if no version information can be detected.</p> <h3><b>browser_beta()</b></h3>
<p>Returns any part of the version after the major and minor version, as a string. For example, for Chrome 36.0.1985.67, this returns &quot;.1985.67&quot;. The beta part of the string can contain any type of alphanumeric characters.</p>
<p>Returns undef if no version information can be detected. Returns an empty string if version information is detected but it contains only a major and minor version with nothing following.</p> <h2>Operating System</h2> <h3><b>os()</b></h3>
<p>Returns one of the following strings, or &quot;undef&quot;:</p>

<pre>  windows, winphone, mac, macosx, linux, android, ios, os2, unix, vms,
  chromeos, firefoxos, ps3, psp, rimtabletos, blackberry, amiga, brew
</pre> <h3><b>os_string()</b></h3>
<p>Returns a human formatted version of the OS name. These names are subject to change and are really meant for display purposes. This may include information additional to what's in <b>os()</b> (e.g. distinguishing various editions of Windows from one another) (although for a way to do that that's more suitable for use in program logic, see below under &quot;OS related properties&quot;).</p>
<p>Returns &quot;undef&quot; if no OS information could be detected.</p> <h3><b>os_version()</b>, <b>os_major()</b>, <b>os_minor()</b>, <b>os_beta()</b></h3>
<p>Returns version information for the OS, if any could be detected. The format is the same as for the <b>browser_version()</b> functions.</p> <h2>Mobile Devices</h2> <h3><b>mobile()</b></h3>
<p>Returns true if the browser appears to belong to a mobile phone or similar device (i.e. one small enough that the mobile version of a page is probably preferable over the desktop version).</p>
<p>In previous versions, tablet devices sometimes had <b>mobile()</b> return true. They are now mutually exclusive.</p> <h3><b>tablet()</b></h3>
<p>Returns true if the browser appears to belong to a tablet device.</p> <h3><b>device()</b></h3>
<p>Returns the type of mobile / tablet hardware, if it can be detected.</p>
<p>Currently returns one of: android, audrey, avantgo, blackberry, dsi, iopener, ipad, iphone, ipod, kindle, n3ds, palm, ps3, psp, wap, webos, winphone.</p>
<p>Returns &quot;undef&quot; if this is not a tablet/mobile device or no hardware information can be detected.</p> <h3><b>device_string()</b></h3>
<p>Returns a human formatted version of the hardware device name. These names are subject to change and are really meant for display purposes. You should use the <b>device()</b> method in your logic. This may include additional information (such as the model of phone if it is detectable).</p>
<p>Returns &quot;undef&quot; if this is not a portable device or if no device name can be detected.</p> <h2>Robots</h2> <h3><b>robot()</b></h3>
<p>If the user agent appears to be a robot, spider, crawler, or other automated Web client, this returns one of the following values:</p>
<p>lwp, slurp, yahoo, bingbot, msnmobile, msn, msoffice, ahrefs, altavista, apache, askjeeves, baidu, curl, facebook, getright, googleadsbot, googleadsense, googlebotimage, googlebotnews, googlebotvideo, googlefavicon, googlemobile, google, golib, indy, infoseek, ipsagent, linkchecker, linkexchange, lycos, malware, mj12bot, nutch, phplib, puf, pythonurllib, rubylib, scooter, specialarchiver, wget, yandexbot, yandeximages, java, headlesschrome, amazonbot, unknown</p>
<p>Returns &quot;unknown&quot; when the user agent is believed to be a robot but is not identified as one of the above specific robots.</p>
<p>Returns &quot;undef&quot; if the user agent is not a robot or cannot be identified.</p>
<p>Note that if a robot crafts a user agent designed to impersonate a particular browser, we generally set properties appropriate to both the actual robot, and the browser it is impersonating. For example, googlebot-mobile pretends to be mobile safari so that it will get mobile versions of pages. In this case, <b>browser()</b> will return 'safari', the properties will generally be set as if for Mobile Safari, the 'robot' property will be set, and <b>robot()</b> will return 'googlemobile'.</p>
<p><b><i>lib()</i></b><i></i></p>
<p>Returns true if the user agent appears to be an HTTP library or tool (e.g. LWP, curl, wget, java). Generally libraries are also classified as robots, although it is impossible to tell whether they are being operated by an automated system or a human.</p>
<p><b><i>robot_string()</i></b><i></i></p>
<p>Returns a human formatted version of the robot name. These names are subject to change and are meant for display purposes. This may include additional information (e.g. robots which return &quot;unknown&quot; from <b>robot()</b> generally can be identified in a human-readable fashion by reading <b>robot_string()</b> ).</p>
<p><b><i>robot_id()</i></b><i></i></p>
<p>This method is currently in beta.</p>
<p>Returns an id consisting of lower case letters, numbers and dashes. This id will remain constant, so you can use it for matching against a particular robot. The ids were introduced in version 3.14. There may still be a few corrections to ids in subsequent releases. Once this method becomes stable the ids will also be frozen.</p>
<p><b><i>all_robot_ids()</i></b><i></i></p>
<p>This method returns an &quot;ArrayRef&quot; of all possible &quot;robot_id&quot; values.</p> <h3><b>robot_version()</b>, <b>robot_major()</b>, <b>robot_minor()</b>, <b>robot_beta()</b></h3>
<p>Returns version information for the robot, if any could be detected. The format is the same as for the <b>browser_version()</b> functions.</p>
<p>Note that if a robot crafts a user agent designed to impersonate a particular browser, we generally return results appropriate to both the actual robot, and the browser it is impersonating. For example, googlebot-mobile pretends to be mobile safari so that it will get mobile versions of pages. In this case, <b>robot_version()</b> will return the version of googlebot-mobile, and <b>browser_version()</b> will return the version of Safari that googlebot-mobile is impersonating.</p> <h2>Browser Properties</h2>
<p>Operating systems, devices, browser names, rendering engines, and true-or-false methods (e.g. &quot;mobile&quot; and &quot;lib&quot;) are all browser properties. For example, calling <b>browser_properties()</b> for Mobile Safari running on an Android will return this list:</p>
<p>('android', 'device', 'mobile', 'mobile_safari', 'safari', 'webkit')</p> <h3><b>browser_properties()</b></h3>
<p>Returns all properties for this user agent, as a list. Note that because a large number of cases must be considered, this will take significantly more time than simply querying the particular methods you care about.</p>
<p>A mostly complete list of properties follows (i.e. each of these methods is both a method you can call, and also a property that may be in the list returned by <b>browser_properties()</b> ). In addition to this list, <b>robot()</b>, <b>lib()</b>, <b>device()</b>, <b>mobile()</b>, and <b>tablet()</b> are all browser properties.</p> <h3>OS related properties</h3>
<p>The following methods are available, each returning a true or false value. Some methods also test for the operating system version. The indentations below show the hierarchy of tests (for example, win2k is considered a type of winnt, which is a type of win32)</p>
<p><b><i>windows()</i></b><i></i></p>

<pre>    win16 win3x win31
    win32
        winme win95 win98
        winnt
            win2k winxp win2k3 winvista win7
            win8
                win8_0 win8_1
            win10
                win10_0
    wince
    winphone
        winphone7 winphone7_5 winphone8 winphone10
</pre>
<p><b><i>dotnet()</i></b><i></i></p>
<p><b><i>x11()</i></b><i></i></p>
<p><b><i>webview()</i></b><i></i></p>
<p><b><i>chromeos()</i></b><i></i></p>
<p><b><i>firefoxos()</i></b><i></i></p>
<p><b><i>mac()</i></b><i></i></p>
<p>mac68k macppc macosx ios</p>
<p><b><i>os2()</i></b><i></i></p>
<p><b><i>bb10()</i></b><i></i></p>
<p><b><i>rimtabletos()</i></b><i></i></p>
<p><b><i>unix()</i></b><i></i></p>

<pre>  sun sun4 sun5 suni86 irix irix5 irix6 hpux hpux9 hpux10
  aix aix1 aix2 aix3 aix4 linux sco unixware mpras reliant
  dec sinix freebsd bsd
</pre>
<p><b><i>vms()</i></b><i></i></p>
<p><b><i>amiga()</i></b><i></i></p>
<p><b><i>ps3gameos()</i></b><i></i></p>
<p><b><i>pspgameos()</i></b><i></i></p>
<p>It may not be possible to detect Win98 in Netscape 4.x and earlier. On Opera 3.0, the userAgent string includes &quot;Windows 95/NT4&quot; on all Win32, so you can't distinguish between Win95 and WinNT.</p> <h3>Browser related properties</h3>
<p>The following methods are available, each returning a true or false value. Some methods also test for the browser version, saving you from checking the version separately.</p>
<p><i>adm</i></p>
<p><i>aol aol3 aol4 aol5 aol6</i></p>
<p><i>applecoremedia</i></p>
<p><i>avantgo</i></p>
<p><i>browsex</i></p>
<p><i>chrome</i></p>
<p><i>dalvik</i></p>
<p><i>emacs</i></p>
<p><i>epiphany</i></p>
<p><i>firefox</i></p>
<p><i>galeon</i></p>
<p><i>icab</i></p>
<p><i>ie ie3 ie4 ie4up ie5 ie5up ie55 ie55up ie6 ie7 ie8 ie9 ie10 ie11</i></p>
<p><i>ie_compat_mode</i></p>
<p>The ie_compat_mode is used to determine if the IE user agent is for the compatibility mode view, in which case the real version of IE is higher than that detected. The true version of IE can be inferred from the version of Trident in the engine_version method.</p>
<p><i>konqueror</i></p>
<p><i>lotusnotes</i></p>
<p><i>lynx links elinks</i></p>
<p><i>mobile_safari</i></p>
<p><i>mosaic</i></p>
<p><i>mozilla</i></p>
<p><i>neoplanet neoplanet2</i></p>
<p><i>netfront</i></p>
<p><i>netscape nav2 nav3 nav4 nav4up nav45 nav45up navgold nav6 nav6up</i></p>
<p><i>obigo</i></p>
<p><i>opera opera3 opera4 opera5 opera6 opera7</i></p>
<p><i>polaris</i></p>
<p><i>pubsub</i></p>
<p><i>realplayer</i></p>
<p>The realplayer method above tests for the presence of either the RealPlayer plug-in &quot;(r1 &quot; or the browser &quot;RealPlayer&quot;.</p>
<p><i>realplayer_browser</i></p>
<p>The realplayer_browser method tests for the presence of the RealPlayer browser (but returns 0 for the plugin).</p>
<p><i>safari</i></p>
<p><i>samsung</i></p>
<p><i>seamonkey</i></p>
<p><i>silk</i></p>
<p><i>staroffice</i></p>
<p><i>ucbrowser</i></p>
<p><i>webtv</i></p>
<p>Netscape 6, even though it's called six, in the User-Agent string has version number 5. The nav6 and nav6up methods correctly handle this quirk. The Firefox test correctly detects the older-named versions of the browser (Phoenix, Firebird).</p> <h3>Device related properties</h3>
<p>The following methods are available, each returning a true or false value.</p>
<p><i>android</i></p>
<p><i>audrey</i></p>
<p><i>avantgo</i></p>
<p><i>blackberry</i></p>
<p><i>dsi</i></p>
<p><i>iopener</i></p>
<p><i>iphone</i></p>
<p><i>ipod</i></p>
<p><i>ipad</i></p>
<p><i>kindle</i></p>
<p><i>kindlefire</i></p>
<p><i>n3ds</i></p>
<p><i>palm</i></p>
<p><i>webos</i></p>
<p><i>wap</i></p>
<p>Note that 'wap' indicates that the device is capable of WAP, not necessarily that the device is limited to WAP only. Most modern WAP devices are also capable of rendering standard HTML.</p>
<p><i>psp</i></p>
<p><i>ps3</i></p> <h3>Robot properties</h3>
<p>These methods are now deprecated and will be removed in a future release. Please use the robot() and robot_id() methods to identify the bots. Use robot_id() if you need to match on a string, since the value that is returned by &quot;robot&quot; could possibly change in a future release.</p>
<p>The following additional methods are available, each returning a true or false value. This is by no means a complete list of robots that exist on the Web.</p>
<p><i>ahrefs</i></p>
<p><i>altavista</i></p>
<p><i>apache</i></p>
<p><i>askjeeves</i></p>
<p><i>baidu</i></p>
<p><i>bingbot</i></p>
<p><i>curl</i></p>
<p><i>facebook</i></p>
<p><i>getright</i></p>
<p><i>golib</i></p>
<p><i>google</i></p>
<p><i>googleadsbot</i></p>
<p><i>googleadsense</i></p>
<p><i>googlemobile</i></p>
<p><i>indy</i></p>
<p><i>infoseek</i></p>
<p><i>ipsagent</i></p>
<p><i>java</i></p>
<p><i>linkexchange</i></p>
<p><i>lwp</i></p>
<p><i>lycos</i></p>
<p><i>malware</i></p>
<p><i>mj12bot</i></p>
<p><i>msn</i></p>
<p><i>msoffice</i></p>
<p><i>puf</i></p>
<p><i>pythonurllib</i></p>
<p><i>rubylib</i></p>
<p><i>slurp</i></p>
<p><i>wget</i></p>
<p><i>yahoo</i></p>
<p><i>yandex</i></p>
<p><i>yandeximages</i></p>
<p><i>headlesschrome</i></p> <h3>Engine properties</h3>
<p>The following properties indicate if a particular rendering engine is being used.</p>
<p><i>webkit</i></p>
<p><i>blink</i></p>
<p><i>gecko</i></p>
<p><i>trident</i></p>
<p><i>presto</i></p>
<p><i>khtml</i></p> <h2>Other methods</h2> <h3><b>user_agent()</b></h3>
<p>Returns the value of the user agent string.</p>
<p>Calling this method with a parameter to set the user agent has now been removed; please use HTTP::BrowserDetect-&gt;<b>new()</b> to pass the user agent string.</p> <h3><b>u2f()</b></h3>
<p>Returns true if this browser and version are known to support Universal Second Factor (U2F). This method will need future updates as more browsers fully support this standard.</p> <h3><b>country()</b></h3>
<p>Returns the country string as it may be found in the user agent string. This will be in the form of an upper case 2 character code. ie: US, DE, etc</p> <h3><b>language()</b></h3>
<p>Returns the language string as it is found in the user agent string. This will be in the form of an upper case 2 character code. ie: EN, DE, etc</p> <h3><b>engine()</b></h3>
<p>Returns the rendering engine, one of the following:</p>
<p>gecko, webkit, blink, khtml, trident, ie, presto, netfront</p>
<p>Note that Chrome versions 38 and above return &quot;blink&quot;, while earlier Chrome versions and other WebKit-based browsers return &quot;webkit&quot;. This is a change from previous versions of this library which returned &quot;webkit&quot; for all WebKit-based browsers including Chrome/Blink.</p>
<p>Returns &quot;undef&quot; if none of the above rendering engines can be detected.</p> <h3><b>engine_string()</b></h3>
<p>Returns a human formatted version of the rendering engine.</p>
<p>Note that Chrome versions 38 and above return &quot;Blink&quot;, while earlier Chrome versions and other WebKit-based browsers return &quot;WebKit&quot;. This is a change from previous versions of this library which returned &quot;WebKit&quot; for all WebKit-based browsers including Chrome/Blink.</p>
<p>Returns &quot;undef&quot; if none of the known rendering engines can be detected.</p> <h3><b>engine_version()</b>, <b>engine_major()</b>, <b>engine_minor()</b>, <b>engine_beta()</b></h3>
<p>Returns version information for the rendering engine, if any could be detected. The format is the same as for the <b>browser_version()</b> functions.</p> <h2>Deprecated methods</h2> <h3><b>device_name()</b></h3>
<p>Deprecated alternate name for <b>device_string()</b></p> <h3><b>version()</b></h3>
<p>This is probably not what you want. Please use either <b>browser_version()</b> or <b>engine_version()</b> instead.</p>
<p>Returns the version (major and minor) as a string.</p>
<p>This function returns wrong values for some Safari versions, for compatibility with earlier code. <b>browser_version()</b> returns correct version numbers for Safari.</p> <h3><b>major()</b></h3>
<p>This is probably not what you want. Please use either <b>browser_major()</b> or <b>engine_major()</b> instead.</p>
<p>Returns the integer portion of the browser version as a string.</p>
<p>This function returns wrong values for some Safari versions, for compatibility with earlier code. <b>browser_version()</b> returns correct version numbers for Safari.</p> <h3><b>minor()</b></h3>
<p>This is probably not what you want. Please use either <b>browser_minor()</b> or <b>engine_minor()</b> instead.</p>
<p>Returns the decimal portion of the browser version as a string.</p>
<p>This function returns wrong values for some Safari versions, for compatibility with earlier code. <b>browser_version()</b> returns correct version numbers for Safari.</p> <h3><b>beta()</b></h3>
<p>This is probably not what you want. Please use <b>browser_beta()</b> instead.</p>
<p>Returns the beta version, consisting of any characters after the major and minor version number, as a string.</p>
<p>This function returns wrong values for some Safari versions, for compatibility with earlier code. <b>browser_version()</b> returns correct version numbers for Safari.</p> <h3><b>public_version()</b>, <b>public_major()</b>, <b>public_minor()</b>, <b>public_beta()</b></h3>
<p>Deprecated. Please use <b>browser_version()</b> and related functions instead.</p> <h3><b>gecko_version()</b></h3>
<p>If a Gecko rendering engine is used (as in Mozilla or Firefox), returns the engine version. If no Gecko browser is being used, or the version number can't be detected, returns undef.</p>
<p>This is an old function, preserved for compatibility; please use <b>engine_version()</b> in new code.</p> <h2>CREDITS</h2>
<p>Lee Semel, lee@semel.net (Original Author)</p>
<p>Peter Walsham (co-maintainer)</p>
<p>Olaf Alders, &quot;olaf at wundercounter.com&quot; (co-maintainer)</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to the following for their contributions:</p>
<p>cho45</p>
<p>Leonardo Herrera</p>
<p>Denis F. Latypoff</p>
<p>merlynkline</p>
<p>Simon Waters</p>
<p>Toni Cebrin</p>
<p>Florian Merges</p>
<p>david.hilton.p</p>
<p>Steve Purkis</p>
<p>Andrew McGregor</p>
<p>Robin Smidsrod</p>
<p>Richard Noble</p>
<p>Josh Ritter</p>
<p>Mike Clarke</p>
<p>Marc Sebastian Pelzer</p>
<p>Alexey Surikov</p>
<p>Maros Kollar</p>
<p>Jay Rifkin</p>
<p>Luke Saunders</p>
<p>Jacob Rask</p>
<p>Heiko Weber</p>
<p>Jon Jensen</p>
<p>Jesse Thompson</p>
<p>Graham Barr</p>
<p>Enrico Sorcinelli</p>
<p>Olivier Bilodeau</p>
<p>Yoshiki Kurihara</p>
<p>Paul Findlay</p>
<p>Uwe Voelker</p>
<p>Douglas Christopher Wilson</p>
<p>John Oatis</p>
<p>Atsushi Kato</p>
<p>Ronald J. Kimball</p>
<p>Bill Rhodes</p>
<p>Thom Blake</p>
<p>Aran Deltac</p>
<p>yeahoffline</p>
<p>David Ihnen</p>
<p>Hao Wu</p>
<p>Perlover</p>
<p>Daniel Stadie</p>
<p>ben hengst</p>
<p>Andrew Moise</p>
<p>Atsushi Kato</p>
<p>Marco Fontani</p>
<p>Nicolas Doye</p> <h2>TO DO</h2>
<p>POD coverage is not 100%.</p> <h2>SEE ALSO</h2>
<p>&quot;Browser ID (User-Agent) Strings&quot;, &lt;http://www.zytrax.com/tech/web/browser_ids.htm&gt;</p>
<p>HTML::ParseBrowser.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc HTTP::BrowserDetect
</pre>
<p>You can also look for information at:</p>
<ul> <li>GitHub Source Repository <p>&lt;https://github.com/oalders/http-browserdetect&gt;</p> </li> <li>Reporting Issues <p>&lt;https://github.com/oalders/http-browserdetect/issues&gt;</p> </li> <li>Search CPAN <p>&lt;https://metacpan.org/module/HTTP::BrowserDetect&gt;</p> </li>
</ul> <h2>CONTRIBUTING</h2>
<p>Patches are certainly welcome, with many thanks for the excellent contributions which have already been received. The preferred method of patching would be to fork the GitHub repo and then send a pull request.</p>
<p>Please include a test case as this will speed up the time to release your changes. Just edit t/useragents.json so that the test coverage includes any changes you have made. Please open a GitHub issue if you have any questions.</p> <h2>AUTHORS</h2>
<ul> <li>Lee Semel &lt;lee@semel.net&gt;</li> <li>Peter Walsham</li> <li>Olaf Alders &lt;olaf@wundercounter.com&gt; (current maintainer)</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 1999 by Lee Semel.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
