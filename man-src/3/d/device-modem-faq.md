---
title: "Device::Modem::FAQ(3)"
name: "device-modem-faq"
section: "3"
letter: "d"
url: "/docs/linux/man/3-device-modem-faq/"
description: "Device::Modem::FAQ – Frequently Asked Questions list about the \"Device::Modem\" perl extension"
---

<p>Device::Modem::FAQ – Frequently Asked Questions list about the &quot;Device::Modem&quot; perl extension</p> <h3>What is &quot;Device::Modem&quot;?</h3>
<p>&quot;Device::Modem&quot; is a perl extension written in pure perl that allows on to communicate with modems, or generically with &quot;AT command set compliant&quot; devices connected to your computer via a <b>serial port</b>.</p> <h3>Who is the author of this work?</h3>
<p>Cosimo Streppone (cosimo@cpan.org), an Italian guy, who works and enjoys writing perl programs and objects. If you want to know more, go to http://www.streppone.it/cosimo/work/perl/</p> <h3>BTW, what is Perl?</h3>
<p>If you are asking that, probably you are in the wrong place.</p>
<p>Perl is a wonderful programming language, that cuts development times, helps developer keep mental health, good life-style, doesn't pollute developer's mind, allows one complete freedom of style, and (from perl manual), <i>gives you enough</i> <i>rope to hang yourself</i>.</p>
<p>Some starting points:</p>
<ul> <li>&lt;http://www.perl.com&gt; - Reference site for Perl programmers</li> <li>&lt;http://www.perl.org&gt; - Perl Mongers home</li> <li>&lt;http://cpan.perl.org&gt; - Comprehensive Perl Archive Network</li> <li>&lt;http://www.perlmonks.org&gt; - Higher Perl souls</li> <li>&lt;http://use.perl.org&gt; - Large Perl community</li>
</ul> <h3>What is an &quot;AT command set&quot;?</h3>
<p>It is a set of standard commands, also called &quot;Hayes&quot;, in which (almost) all commands begin with &quot;AT&quot; prefix and they allow one to control a modem, router, whatever device. Also cellular phones work with a subset of standard &quot;AT&quot; commands.</p> <h3>What is a modem?</h3>
<p>What the heck are you doing here? http://www.google.com/search?q=Tech+glossary+modem</p> <h3>What are the requisites of &quot;Device::Modem&quot;?</h3>
<p>You must have:</p>
<ul> <li>A working computer with a standard RS-232 serial port</li> <li>An AT-compliant device (a modem will do perfectly here :-)</li> <li>A working Perl installation</li> <li>&quot;Device::SerialPort&quot; module installed if you are on some unix platform. &quot;Win32::SerialPort&quot; module installed if you are on Win32 platform.</li>
</ul> <h3>Is it multi-platform?</h3>
<p>&quot;Device::Modem&quot; works close to the serial port communication layer, which varies on many platforms. It relies on &quot;Device::SerialPort&quot; and &quot;Win32::SerialPort&quot; modules for all low-level communication layer.</p>
<p>It tries to build a platform independent layer above these two low-level modules, so developers don't need to distinguish among different platforms.</p>
<p>It's been reported to work on &quot;Win32&quot;, &quot;Linux&quot;, &quot;Mac OS X&quot;, &quot;FreeBSD&quot;, &quot;NetBSD&quot;, &quot;OpenBSD&quot;, &quot;ARM-Linux&quot; and &quot;Solaris&quot;.</p> <h3>Can I use it for my commercial application?</h3>
<p>Yes, it is allowed by its license, that is the same as Perl language. If you are using it in a commercial package, or plan to do so, please inform the author (Cosimo Streppone, cosimo@cpan.org &lt;mailto:cosimo@cpan.org&gt;). Thank you.</p> <h3>Why the [insert_you_preferred_feature_here] does not work?</h3>
<p>This is an open-source software developed in my little home spare time and for my personal interest and amusement. This module has a test suite, but it is not very extensive, so it is possible that some feature X does not work, or it is not implemented yet or I cannot test it.</p>
<p>If you are in this situation, please contact me &lt;mailto:cosimo@cpan.org&gt; and provide the following information:</p>
<ul> <li>Your operating system version and architecture. Complete output of &quot;perl -V&quot; command is good for this.</li> <li>Your perl version. Again &quot;perl -V&quot;.</li> <li>Your &quot;Device::Modem&quot;, &quot;Device::SerialPort&quot; and (if you are using it) &quot;Device::Gsm&quot; version. In case of doubt, send the output of:  <pre>        perl -MDevice::Modem -le 'print Device::Modem-&gt;VERSION'
    </pre> </li>
</ul>
<p>Thank you.</p> <h3>Do XModem transfers work?</h3>
<p>This is definitely reported to be working by several users, who also contributed patches and tested the feature.</p>
<p>Otherwise, just look at Aaron Mitti's Device::SerialPort::Xmodem CPAN module.</p> <h3>XModem sucks. What about ZModem?</h3>
<p>It might seem that XModem and ZModem should be well over dead at this point. But, looks like several old/new devices still support them.</p>
<p>So, <b>ZModem</b> support has been contributed by a user, and will be added to the main release Soon(tm).</p> <h3>Why I keep getting &quot;can't open device: /dev/xxxxx at .../Modem.pm line 468&quot; errors ?</h3>
<p>First of all, be sure to use <b>Device::Modem version 1.52+</b>.</p>
<p>Probably you don't have the correct permissions to access your modem device (usually /dev/modem, or /dev/ttyS0 on unix and COM1/COM2/... on windows). Or you are trying to use the examples that come with Device::Modem distribution with an older version (Device::Modem &lt;= 1.33).</p>
<p>In this case, you should upgrade to Device::Modem 1.52+.</p> <h3>Why I get the error &quot;Can't call method &quot;purge_all&quot; on an undefined value at .../Modem.pm line 545&quot; ?</h3>
<p>Again, <b>upgrade to Device::Modem version 1.52+</b>.</p>
<p>If you get this error, it means that the communication port could not be opened. Most probably you don't have permissions to access your serial port, or you have used a wrong device name (check your device entry in &quot;/dev&quot; folder).</p>
<p>Since version 1.52, Device::Modem::connect() will try to automatically reconnect if your port connection shuts down, or the &quot;Device::SerialPort&quot;, or &quot;Win32::SerialPort&quot; underlying object is deleted or invalidated.</p>
<p>You should really upgrade to Device::Modem 1.52+.</p> <h3>Can I make voice calls with this modem?</h3>
<p><b>No</b>. What you can do, is voice call <b>dialing</b>. After the dialing though, you have to speak. Your computer can not do that, unless you have a PBX board, at least not with Device::Modem.</p> <h3>This module is pretty slow. What can I do?</h3>
<p>Make sure you are using that latest version. From version 1.30, the main &quot;send-command&quot; / &quot;wait-answer&quot; cycle has been sensibly improved for speed, though you now have to specify a timeout if you want the module to wait an answer if modem is not ready.</p>
<p>Probably this is the better compromise...</p> <h3>Can I make a [insert_your_preferred_number_here] euro donation to you for this fantastic module?</h3>
<p>Oh, yes! Please feel free to contact cosimo@cpan.org to decide details about this... :-)</p> <h3>I think you are a ?#!x$*z!#(!* and your software sucks</h3>
<p>Uh.</p>
<p>Please contact me, so I can improve my software design, ideas and coding, but only if you explain the reasons of your criticism. Thank you.</p>
