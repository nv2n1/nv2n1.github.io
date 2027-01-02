---
title: "Net::CLI::Interact::Role::Prompt(3)"
name: "net-cli-interact-role-prompt"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-cli-interact-role-prompt/"
description: "Net::CLI::Interact::Role::Prompt – Command-line prompt management"
---

<p>Net::CLI::Interact::Role::Prompt – Command-line prompt management</p> <h2>DESCRIPTION</h2>
<p>This is another core component of Net::CLI::Interact, and its role is to keep track of the current prompt on the connected command line interface. The idea is that most CLI have a prompt where you issue commands, and are returned some output which this module gathers. The prompt is a demarcation between each command and its response data.</p>
<p>Note that although we &quot;keep track&quot; of the prompt, Net::CLI::Interact is not a state machine, and the choice of command issued to the connected device bears no relation to the current (or last matched) prompt.</p> <h2>INTERFACE</h2> <h3>set_prompt( $prompt_name )</h3>
<p>This method will be used most commonly by applications to select and set a prompt from the Phrasebook which matches the current context of the connected CLI session. This allows a sequence of commands to be sent which share the same Prompt.</p>
<p>The name you pass in is looked up in the loaded Phrasebook and the entry's regular expression stored internally. An exception is thrown if the named Prompt is not known.</p>
<p>Typically you would either refer to a Prompt in a Macro, or set the prompt you are expecting once for a sequence of commands in a particular CLI context.</p>
<p>When a Macro completes and it has been defined in the Phrasebook with an explicit named Prompt at the end, we can assume the user is indicating some change of context. Therefore the &quot;prompt&quot; is <i>automatically updated</i> on such occasions to have the regular expression from that named Prompt.</p> <h3>prompt_re</h3>
<p>Returns the current Prompt in the form of a regular expression reference. The Prompt is used as a default to catch the end of command response output, when a Macro has not been set up with explicit Prompt matching.</p>
<p>Typically you would either refer to a Prompt in a Macro, or set the prompt you are expecting once for a sequence of commands in a particular CLI context.</p> <h3>unset_prompt</h3>
<p>Use this method to empty the current &quot;prompt&quot; setting (see above). The effect is that the module will automatically set the Prompt for itself based on the last line of output received from the connected CLI. Do not use this option unless you know what you are doing.</p> <h3>has_set_prompt</h3>
<p>Returns True if there is currently a Prompt set, otherwise returns False.</p> <h3>prompt_looks_like( $name )</h3>
<p>Returns True if the current prompt matches the given named prompt. This is useful when you wish to make a more specific check on the current prompt.</p> <h3>find_prompt( $wake_up? )</h3>
<p>A helper method that consumes output from the connected CLI session until a line matches any one of the named Prompts in the loaded Phrasebook, at which point no more output is consumed. As a consequence the &quot;prompt&quot; will be set (see above).</p>
<p>This might be used when you're connecting to a device which maintains CLI state between session disconnects (for example a serial console), and you need to discover the current state. However, &quot;find_prompt&quot; is executed automatically for you if you call a &quot;cmd&quot; or &quot;macro&quot; before any interaction with the CLI.</p>
<p>The current device output will be scanned against all known named Prompts. If nothing is found, the default behaviour is to die. Passing a positive number to the method (as $wake_up) will instead send the content of our &quot;wake_up_msg&quot; slot (see below), typically a carriage return, and try to match again. The idea is that by sending one carriage return, the connected device will print its CLI prompt. This &quot;send and try to match&quot; process will be repeated up to &quot;$wake_up&quot; times.</p> <h3>wake_up_msg</h3>
<p>Text sent to a device within the &quot;find_prompt&quot; method if no output has so far matched any known named Prompt. Default is the value of the <i>output record</i> <i>separator</i> from the Transport (one newline).</p> <h3>last_prompt</h3>
<p>Returns the Prompt which most recently was matched and terminated gathering of output from the connected CLI. This is a simple text string.</p> <h3>last_prompt_re</h3>
<p>Returns the text which was most recently matched and terminated gathering of output from the connected CLI, as a quote-escaped regular expression with line start and end anchors.</p>
