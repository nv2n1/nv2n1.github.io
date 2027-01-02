---
title: "Net::CLI::Interact::Transport::Base(3)"
name: "net-cli-interact-transport-base"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-cli-interact-transport-base/"
description: "Net::CLI::Interact::Transport::Base – Spawns an Interactive CLI Session"
---

<p>Net::CLI::Interact::Transport::Base – Spawns an Interactive CLI Session</p> <h2>DESCRIPTION</h2>
<p>This module provides a generic cross-platform API with the purpose of interacting with a command line interface.</p>
<p>On Windows the IPC::Run module is used and on Unix when IO::Pty is available (it requires a compiler) Net::Telnet, else &quot;IPC::Run&quot;. In all cases, a program such as openssh is started and methods provided to send and receive data from the interactive session.</p>
<p>You should not use this class directly, but instead inherit from it in specific Transport that will set the application command line name, and marshall any runtime options. The OS platform is detected automatically.</p> <h2>INTERFACE</h2> <h3>init</h3>
<p>This method <i>must</i> be called before any other, to bootstrap the application wrapper module (IPC::Run or Net::Telnet). However, via Net::CLI::Interact's &quot;cmd&quot;, &quot;match&quot; or &quot;find_prompt&quot; it will be called for you automatically.</p>
<p>Two attributes of the specific loaded Transport are used. First the Application set in &quot;app&quot; is of course required, plus the options in the Transport's &quot;runtime_options&quot; are retrieved, if set, and passed as command line arguments to the Application.</p> <h3>connect_ready</h3>
<p>Returns True if &quot;connect&quot; has been called successfully, otherwise returns False.</p> <h3>disconnect</h3>
<p>Undefines the application wrapper flushes any output data buffer such that the next call to &quot;cmd&quot; or &quot;macro&quot; will cause a new connection to be made. Useful if you intentionally timeout a command and end up with junk in the output buffer.</p> <h3>do_action</h3>
<p>When passed a Net::CLI::Interact::Action instance, will execute the contained instruction on the connected CLI. This might be a command to &quot;send&quot;, or a regular expression to &quot;match&quot; in the output.</p>
<p>Features of the commands and prompts are supported, such as Continuation matching (and slurping), and sending without an <i>output record separator</i>.</p>
<p>On failing to succeed with a Match, the module will time-out (see &quot;timeout&quot;, below) and raise an exception.</p>
<p>Output returned after issuing a command is stored within the Match Action's &quot;response&quot; and &quot;response_stash&quot; slots by this method, with the latter then marshalled into the correct &quot;send&quot; Action by the ActionSet.</p> <h3>put( @data )</h3>
<p>Items in @data are joined together by an empty string and sent as input to the connected program's interactive session.</p> <h3>pump</h3>
<p>Attempts to retrieve pending output from the connected program's interactive session. Returns true if there is new data available in the buffer, else will time-out and raise a Perl exception. See &quot;buffer&quot; and &quot;timeout&quot;.</p> <h3>flush</h3>
<p>Empties the buffer used for response data returned from the connected CLI, and returns that data as a single text string (possibly with embedded newlines).</p> <h3>timeout( $seconds? )</h3>
<p>When &quot;do_action&quot; is polling for response data matching a regular expression Action, it will eventually time-out and throw an exception if nothing matches and no more data arrives.</p>
<p>The number of seconds to wait is set via this method, which will also return the current value of &quot;timeout&quot;. The default value is 10 seconds.</p> <h3>irs_re</h3>
<p>Returns the Regular Expression reference used to split lines of response from the connected device. In the end, you will only receive data from this module separated by the &quot;ors&quot; value (by default a newline character). The &quot;irs_re&quot; is used internally by the module and is:</p>

<pre> qr/(?:\015\012|\015|\012)/  # i.e. CRLF or CR or LF
</pre> <h3>ors</h3>
<p>Line separator character(s) appended to a command sent to the connected CLI. This defaults to a newline on the application's platform.</p> <h3>logger</h3>
<p>Slot for storing a reference to the application's Logger object.</p> <h3>is_win32</h3>
<p>Returns true if the current platform is Windows. Can be called as either a class or instance method.</p> <h3>app</h3>
<p>Location and name of the program used to establish an interactive CLI session. On Unix platforms this will be &quot;ssh&quot; (openssh), &quot;telnet&quot;, or &quot;cu&quot; (serial line). On Windows this must be the &quot;plink.exe&quot; program.</p> <h3>connect_options</h3>
<p>Slot for storing a set of options for the specific loaded Transport, passed by the user of Net::CLI::Interact as a hash ref. Do not access this directly, but instead use &quot;runtime_options&quot; from the specific Transport class.</p> <h3>wrapper</h3>
<p>Slot for storing the application wrapper instance (IPC::Run or Net::Telnet). Do not mess with this unless you know what you are doing.</p> <h3>buffer</h3>
<p>After &quot;pump&quot; returns successfully, the output most recently received is stored in this slot. Do not access this directly, but instead use the &quot;flush&quot; method.</p> <h3>stash</h3>
<p>During long sections of output, this slot allows more efficient detection of matches. Older data is placed here, and only the most recent line of data is stored in the &quot;buffer&quot;. That's why &quot;flush&quot; is the only way to ensure you get all the output data in one go.</p> <h2>NOTES</h2>
<p><b>FIXME</b>: On Unix, when the Telnet transport is selected but &quot;IP::Pty&quot; is unavailable, &quot;Net::Telnet&quot; can still be used, but currently &quot;IPC::Run&quot; is used instead.</p>
