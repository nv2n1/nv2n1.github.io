---

title: "exo-open(1)"
name: "exo-open"
section: "1"
letter: "e"
url: "/docs/linux/man/1-exo-open/"
description: "exo-open – Open URLs and launch preferred applications"
---

<p>exo-open – Open URLs and launch preferred applications</p> <h2>SYNOPSIS</h2>
<p>exo-open [[url]...]</p><p>exo-open --launch [category] [[parameter]...]</p><h2>DESCRIPTION</h2>
<p><b>exo-open</b> is a command line frontend to the <b>Xfce Preferred Applications</b> framework. It can either be used to open a list of <i>url</i>s with the default URL handler or launch the preferred application for a certain category.</p> <h2>INVOCATION</h2>
<p><b>exo-open</b> either takes a list of URLs and tries to open each of them using the default handler, or, when using the <b>--launch</b> tries to launch the preferred application for a certain category, optionally passing any number of <i>parameter</i>s to the application.</p> <h3>Options</h3>
<p><b>-?</b>, <b>--help</b></p>
<p>Print brief help and exit.</p>
<p><b>-v</b>, <b>--version</b></p>
<p>Print version information and exit.</p>
<p><b>--working-directory</b> <i>directory</i></p>
<p>When using the <b>--launch</b> option and this option is specified as well, the application will be run in the given <i>directory</i>. This is primarily useful when running the preferred <b>TerminalEmulator</b> from another application and you want the command in the terminal window to be run in a specific directory.</p>
<p><b>--launch</b> <i>category</i> <i>parameters...</i></p>
<p>Launch the preferred application for the given <i>category</i> with the optional <i>parameters...</i>, where <i>category</i> is either <b>WebBrowser</b>, <b>MailReader</b>, <b>TerminalEmulator</b> or <b>FileManager</b>.</p>
<p>If you do not specify the <b>--launch</b> option, <b>exo-open</b> will open all specified URLs with their preferred URL handlers. Else, if you specify the <b>--launch</b> option, you can select which preferred application you want to run, and pass additional <i>parameters</i> to the application (i.e. for <b>TerminalEmulator</b> you can pass the command line that should be run in the terminal).</p> <h2>COMPOSING EMAILS</h2>
<p><b>exo-open</b> allows users and developers to open the preferred email composer from the command line by simply invoking <b>exo-open mailto:USER@HOST.TLD</b>. This will open the composer window with <i>USER@HOST.TLD</i> as the recipient. This syntax is supported by all <b>MailReader</b>s. In addition the <b>MailReader</b>s that ship as part of libexo also support extended mailto:-URIs (but be aware that user-defined mailers do not necessarily support this), which allows you to also specify default values for the subject and the body of the mail, add additional recipients (both Cc: and To:) and attach files to emails. For example <i>mailto:foo@foo.org?cc=bar@bar.org&amp;subject=Foo&amp;attach=/foo/bar.txt</i> tells the composer to start an email to foo@foo.org and bar@bar.org with Foo in the subject and the file /foo/bar.txt attached to the message.</p> <h2>AUTHOR</h2>
<p><b>exo-open</b> was written by Benedikt Meurer &lt;benny@xfce.org&gt;.</p>
<p>This manual page was provided by Benedikt Meurer &lt;benny@xfce.org&gt;.</p>
