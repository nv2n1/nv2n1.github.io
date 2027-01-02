---
title: "Wx(3)"
name: "wx"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wx/"
description: "Wx – interface to the wxWidgets cross-platform GUI toolkit"
---

<p>Wx – interface to the wxWidgets cross-platform GUI toolkit</p> <h2>SYNOPSIS</h2>
<pre><code>    use Wx;
    my $app = Wx::SimpleApp-&gt;new;
    my $frame = Wx::Frame-&gt;new( undef, -1, 'Hello, world!' );
    $frame-&gt;Show;
    $app-&gt;MainLoop;</code></pre><h2>DESCRIPTION</h2>
<p>The Wx module is a wrapper for the wxWidgets (formerly known as wxWindows) GUI toolkit.</p>
<p>This module comes with extensive documentation in HTML format; you can download it from http://wxperl.sourceforge.net/</p> <h2>INSTALLATION</h2>
<p>Please see <i>docs/INSTALL.pod</i> in source package.</p> <h2>Runtime Assertions</h2>
<p>For wxWidgets 2.9.3 and greater, Wx can switch runtime assertions on and off. In wxWidgets 2.9.x and above, there are three levels of debugging</p>
<p>0 - No debug assertions 1 - Low cost debug assertions 2 - All debug assertions</p>
<p>If you used Alien::wxWidgets 0.61 or greater to build your wxWidgets, then the libraries will be built using debug level 1. If you specified --wxWidgets-debug for a debug build, then debug level 2 will have been used.</p>
<p>By default in Wx, debug assertions are switched off. However you may switch assertions on by using</p>

<pre> Wx::EnableDefaultAssertHandler();
</pre>
<p>you can switch assertions off again by using</p>

<pre> Wx::DisableAssertHandler();
</pre>
<p>You may also set an environment variable to cause all invocations of Wx to call <b>Wx::EnableDefaultAssertHandler()</b>.</p>

<pre> export WXPERL_OPTIONS=ENABLE_DEFAULT_ASSERT_HANDLER
</pre>
<p>This may be useful during tests.</p>
<p>The environment setting WXPERL_OPTIONS can contain multiple options. Options are checked for using a simple regex match. So</p>

<pre> export WXPERL_OPTIONS=&quot;ENABLE_DEFAULT_ASSERT_HANDLER SOME_OTHER_SETTING&quot;
</pre>
<p>would evaluate as ENABLE_DEFAULT_ASSERT_HANDLER being set.</p>
<p>If you want to handle assert failures yourself you can override wxApp::OnAssertFailure in your Wx::App derived class.</p>

<pre>  sub OnAssertFailure {
    my ( $self, $file, $line, $function, $condition, $msg ) = @_;
    ......
  }
</pre>
<p>For wxWidgets 2.8.x, the assert methods have no effect. You may however still usefully override wxApp::OnAssertFailure in a debug build.</p> <h2>Running on Mac OSX</h2>
<p>From version 0.98 wxPerl no longer needs to use the special startup executable 'wxperl' to run scripts on the Mac. The ordinary perl interpreter now works without problems. This is because wxPerl now contains code that brings the running application to the front and gives it the focus.</p>
<p>In a syntax checking editor you may prevent Wx code from being given focus as the front process by setting an environment variable</p>

<pre> export WXPERL_OPTIONS=NO_MAC_SETFRONTPROCESS
</pre>
<p>or</p>

<pre> $ENV{WXPERL_OPTIONS} = 'NO_MAC_SETFRONTPROCESS';
</pre>
<p>The environment setting WXPERL_OPTIONS can contain multiple options. Options are checked for using a simple regex match. So</p>

<pre> export WXPERL_OPTIONS=&quot;NO_MAC_SETFRONTPROCESS SOME_OTHER_SETTING&quot;
</pre>
<p>would evaluate as NO_MAC_SETFRONTPROCESS being set.</p>
<p>The code that makes the SetFrontProcess call is in Wx::Mini as</p>

<pre> Wx::MacSetFrontProcess();
</pre>
<p>so it is also straightforward to override this method if you wish.</p>
<p>Finally, any code can force the running application to become the front process regardless of environment settings by calling the xs method directly. (Note the underscore in the method name).</p>

<pre> Wx::_MacSetFrontProcess();
</pre> <h2>Locale Behaviour</h2>
<p>Beginning with 2.9.0 wxWidgets sets the application locale to the current system locale. Formally in wxWidgets 2.8.x, the locale by default was 'C'.</p>
<p>A problem arises because in addition to loading gettext translation files, this affects other C calls like printf, sprintf,...</p>
<p>Perl makes calls to these functions when formatting numbers. Number formatting always uses underlying C library functions. The statements 'use locale', or 'no locale' make no difference here.</p>
<p>So, if your locale is 'de' then when Wx starts, the C library locale gets set accordingly.</p>

<pre>  use Wx;
  print 8.3
</pre>
<p>will output 8,3 to the terminal. Formatting uses ',' as the fractional separator.</p>
<p>This, whilst possibly correct, isn't what most users will be expecting.</p>
<p>If you want to set the locale to the system default you can do so explicitly.</p>

<pre>  $app-&gt;{locale} = Wx::Locale-&gt;new( &amp;Wx::wxLANGUAGE_DEFAULT );
</pre>
<p>You can then also reset just the locale for number formatting to 'C' if that is what you require</p>

<pre>  use POSIX qw( setlocale LC_NUMERIC );
  setlocale( LC_NUMERIC, C );
</pre>
<p>This code applies equally regardless of which wxWidgets version is being used.</p> <h2>Windows XP look</h2>
<p>For standalone (packed using PAR, Perl2Exe, Perl2App, ...) applications to get Windows XP look, a file named &quot;App.exe.manifest&quot; (assuming the program is named &quot;App.exe&quot;) and containing the text below must either be placed in the same directory as the executable file or compiled into the file itself. The module Win32::Exe can place a manifest in an executable file</p>

<pre>  &lt;?xml version=&quot;1.0&quot; encoding=&quot;UTF-8&quot; standalone=&quot;yes&quot;?&gt;
  &lt;assembly xmlns=&quot;urn:schemas-microsoft-com:asm.v1&quot; manifestVersion=&quot;1.0&quot;&gt;
    &lt;assemblyIdentity version=&quot;1.0.0.0&quot; type=&quot;win32&quot; name=&quot;Super.wxPerl.Application&quot; /&gt;
    &lt;description&gt;Super wxPerl Application&lt;/description&gt;
    &lt;dependency&gt;
        &lt;dependentAssembly&gt;
            &lt;assemblyIdentity type=&quot;win32&quot; 
             name=&quot;Microsoft.Windows.Common-Controls&quot; 
             version=&quot;6.0.0.0&quot; 
             publicKeyToken=&quot;6595b64144ccf1df&quot; 
             language=&quot;*&quot;
             processorArchitecture=&quot;*&quot; /&gt;
        &lt;/dependentAssembly&gt;
    &lt;/dependency&gt;
    &lt;trustInfo xmlns=&quot;urn:schemas-microsoft-com:asm.v3&quot;&gt;
        &lt;security&gt;
            &lt;requestedPrivileges&gt;
                &lt;requestedExecutionLevel level=&quot;asInvoker&quot; uiAccess=&quot;false&quot; /&gt;
            &lt;/requestedPrivileges&gt;
        &lt;/security&gt;
    &lt;/trustInfo&gt;
  &lt;/assembly&gt;
</pre> <h2>AUTHOR</h2>
<p>Mattia Barbon &lt;mbarbon@cpan.org&gt;</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
