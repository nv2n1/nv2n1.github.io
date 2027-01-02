---
title: "Net::CLI::Interact::Manual::Cookbook(3)"
name: "net-cli-interact-manual-cookbook"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-cli-interact-manual-cookbook/"
description: "Net::CLI::Interact::Manual::Cookbook – Miscellaneous recipes"
---

<p>Net::CLI::Interact::Manual::Cookbook – Miscellaneous recipes</p> <h2>Windows Support</h2>
<p>The library works just fine under native windows (i.e use something like Strawberry Perl - no need for cygwin), for Telnet, Serial and SSH connections. However one additional step is required for you to have success:</p>
<p>You <b>must</b> download the &quot;plink.exe&quot; application, and pass its filesystem location in the &quot;app&quot; parameter to &quot;new()&quot;. Do not try to use any other Telnet or SSH programs (for instance the Windows bundled &quot;telnet&quot;) - they <i>will not work</i>. Here's an example, if &quot;plink.exe&quot; is on your Desktop:</p>

<pre> my $s = Net::CLI::Interact-&gt;new(
     personality =&gt; &quot;cisco&quot;,
     transport =&gt; &quot;Telnet&quot;,
     (Net::CLI::Interact::Transport::is_win32() ?
         (app =&gt; &quot;$ENV{HOMEPATH}\\Desktop\\plink.exe&quot;) : () ),
 );
</pre> <h2>Unix Support</h2>
<p>The library works fine on most Unix platforms. It will try to use the native &quot;telnet&quot;, &quot;ssh&quot; (openssh) and &quot;cu&quot; programs for Telnet, SSH and Serial connections, respectively. If you want to use another application, pass it in the &quot;app&quot; parameter to &quot;new&quot;.</p>
<p>In some Unix environments there can be zombie child processes left around after running your script. If this happens, set the &quot;reap&quot; option, like so:</p>

<pre> my $s = Net::CLI::Interact-&gt;new(
     personality =&gt; &quot;cisco&quot;,
     transport =&gt; &quot;Telnet&quot;,
     connect_options =&gt; {
        reap =&gt; 1,
    },
 );
</pre> <h2>Running Commands</h2> <h3>Simple Commands</h3>
<p>Simply send the command you wish to execute to the session. If not already done, a connection to the device will be established automatically:</p>

<pre> $s-&gt;cmd('show ip int br');
</pre>
<p>Normally this matches against a default prompt, which has been discovered automatically, or set by you:</p>

<pre> $s-&gt;set_prompt('user_prompt');
</pre>
<p>It's also possible to pass in a custom prompt for this command only:</p>

<pre> $s-&gt;cmd('show ip int br', { match =&gt; qr/special prompt&gt;$/ });
</pre>
<p>However be aware that a side effect of this is that the custom prompt becomes the new default prompt for subsequent commands or macros.</p> <h3>Macro Commands</h3>
<p>Call a predefined Macro from the phrasebook using this method:</p>

<pre> $s-&gt;macro('write_mem');
</pre>
<p>Sometimes the Macro needs parameters:</p>

<pre> $s-&gt;macro('to_priv_exec', { params =&gt; ['my_password'] });
</pre>
<p>You can't really create a Macro on the fly very easily, but with suitable use of &quot;cmd()&quot;, &quot;set_prompt()&quot;, and the &quot;match&quot; option to &quot;cmd()&quot; it's possible to achieve some simple flexibility.</p> <h2>Reconfiguring On-the-Fly</h2> <h3>Phrasebook</h3>
<p>It's possible to load a new phrasebook by the following method, which must be passed at least the name of the personality:</p>

<pre> $s-&gt;set_phrasebook({ personality =&gt; 'ios' });
</pre>
<p>You can pass any options which the Phrasebook module itself would take.</p> <h3>Prompt</h3>
<p>The current prompt can be changed by passing the name of the new Prompt as it is known by the phrasebook:</p>

<pre> $s-&gt;set_prompt('name');
</pre>
<p>If you want to test whether the current prompt matches a different named Prompt from the phrasebook, this method can be used:</p>

<pre> $s-&gt;prompt_looks_like('name');
</pre> <h2>Logging</h2>
<p>A generic logging service is available through the &quot;$session-&gt;logger&quot; object, which is based on Log::Dispatch. You can configure the logger at startup quite easily. See the Net::CLI::Interact::Logger manual page for details of the interface (config for any option can simply be passed to &quot;Net::CLI::Interact-&gt;new()&quot;).</p> <h3>Destinations</h3>
<p>The default configuration sends logging messages to standard output. Let's say you also want to append them to a log file:</p>

<pre> my $s = Net::CLI::Interact-&gt;new({
     log_config =&gt; {
         dispatchers =&gt; ['screen','file'],
         screen =&gt; {
             class =&gt; 'Log::Dispatch::Screen',
             min_level =&gt; 'warning',
         },
         file =&gt; {
             class =&gt; 'Log::Dispatch::File',
             min_level =&gt; 'debug',
             filename =&gt; '/var/log/myapp.log',
             mode =&gt; 'append',
             format =&gt; '[%d] %m',
         },
     },
     # etc...
 });
</pre>
<p>Note that some keys are required, such as the &quot;class&quot; and &quot;min_level&quot; but others depend on the particular class being used. See Log::Dispatch::Config for more details.</p> <h3>Log Levels and Categories</h3>
<p>Each log message has a standard log level (&quot;debug&quot;, &quot;warning&quot;, etc) but also a <i>category</i> which is a concept local to this module. Categories allow more filtering of what is logged. Each time a message is logged through &quot;$s-&gt;logger-&gt;log(...)&quot; it has a level and category.</p>
<p>Messages are only emitted if they pass the specific level set for that category. In this way we can suppress messages about the transport but, for example, show messages about prompt-matching at a debug level.</p>
<p>You can very easily set the log level for all categories using either the &quot;set_global_log_at&quot; option to &quot;new()&quot;, or the &quot;NCI_LOG_AT&quot; environment variable.</p>
<p>To configure these filters, use the &quot;log_flags&quot; option together with the list of default log categories used by &quot;Net::CLI::Interact&quot;. For example:</p>

<pre> my $s = Net::CLI::Interact-&gt;new({
     log_flags =&gt; {
         (map {$_ =&gt; 'notice'} Net::CLI::Interact-&gt;default_log_categories()),
         dialogue =&gt; 'info',
     },
     # etc...
 });
</pre>
<p>This example would set all categories to &quot;notice&quot; level except for the &quot;dialogue&quot; category, which is set to &quot;info&quot; level to get more output (on what is sent and received by each command).</p> <h2>Phrasebook Libraries</h2>
<p>You can override or add to the device command phrasebooks which ship with this distribution. To start with, check the shipped dictionary for your device's current level of support, at &lt;https://github.com/ollyg/Net-CLI-Interact/tree/master/share/phrasebook&gt;.</p>
<p>If you want to add either some prompts or macros, first read the documentation for these systems at Net::CLI::Interact::Phrasebook.</p>
<p>All phrasebooks can inherit from others, and this is based on their location in a filesystem tree. See the phrasebooks bundled with the Net::CLI::Interact distribution for an example of this in action.</p>
<p>If you wish to override a phrasebook entry, simply set &quot;add_library&quot; in your code, and then create a file at the same relative point beneath that library directory as the original version shipped with the &quot;Net::CLI::Interact&quot; module, for example &quot;&quot;&lt;add_library&gt;/cisco/pixos/pixos7/my_phrases&quot;&quot;.</p>
<p>The file itself (&quot;my_phrases&quot;) does not have to be the same name as the original, and you can have more than one file if it helps. Only the directory is matched against your chosen &quot;personality&quot; and then all files in there, and higher in the &quot;add_library&quot; tree, and distribution &quot;library&quot; tree, are loaded.</p>
<p>To check what phrasebooks and prompts/macros are loaded, run your script with debug level set to &quot;notice&quot;. The easiest way to do this is by setting the environment variable &quot;NCI_LOG_AT=notice&quot;.</p> <h2>Phrasebook Entries</h2> <h3>Prompts</h3>
<p>These are nothing more than named regular expressions:</p>

<pre> prompt configure
     match /\(config[^)]*\)# ?$/
</pre> <h3>Macros</h3>
<p>This example waits for the device to ask &quot;[startup-config]?&quot; and then responds with the text &quot;startup-config&quot;. Remember, there is an implicit &quot;match&quot; statement added at the end, which is the current prompt.</p>

<pre> macro copy_run_start
     send copy running-config startup-config
     match /Destination filename \[startup-config\]\?$/
     send startup-config
</pre>
<p>To send instead a &quot;press&quot; of the Return key (<i>output record separator</i>), use:</p>

<pre> macro write_mem
     send copy running-config startup-config
     match /Destination filename \[startup-config\]\?$/
     send ''
</pre>
<p>To instead allow the user to pass in the file name, use a &quot;sprintf&quot; format.</p>

<pre> macro save_to_file
     send copy running-config startup-config
     match /Destination filename \[startup-config\]\?$/
     send %s
</pre>
<p>The user <i>must</i> then pass a parameter to the &quot;macro&quot; call, even if it's an empty string:</p>

<pre> $s-&gt;macro('save_to_file', { params =&gt; ['file_name'] });
 # or
 $s-&gt;macro('save_to_file', { params =&gt; [''] });
</pre> <h3>Continuations</h3>
<p>These are Macros which start with a match instead of a send:</p>

<pre> macro more_pages
     match / --More-- /
     send ' '
</pre>
<p>Note that the parameter of the &quot;send&quot; is <i>not</i> sent with a Return character (<i>output record separator</i>) appended.</p>
<p>When included in a macro, the continuation can be in-line, like this:</p>

<pre> macro show_ip_route
     send show ip route
     follow / --More-- / with ' '
</pre>
