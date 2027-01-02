---
title: "Net::CLI::Interact::Role::Engine(3)"
name: "net-cli-interact-role-engine"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-cli-interact-role-engine/"
description: "Net::CLI::Interact::Role::Engine – Statement execution engine"
---

<p>Net::CLI::Interact::Role::Engine – Statement execution engine</p> <h2>DESCRIPTION</h2>
<p>This module is the core of Net::CLI::Interact, and serves to take entries from your loaded Phrasebooks, issue them to connected devices, and gather the returned output.</p> <h2>INTERFACE</h2> <h3>cmd( $command_statement, \%options? )</h3>
<p>Execute a single command statement on the connected device, and consume output until there is a match with the current <i>prompt</i>. The statement is executed verbatim on the device, with a newline appended.</p>
<p>The following options are supported:</p>
<dl> 
<dt>&quot;timeout =&gt; $seconds&quot; (optional)</dt> 
<dd>Sets a value of &quot;timeout&quot; for the Transport local to this call of &quot;cmd&quot;, that overrides whatever is set in the Transport, or the default of 10 seconds.</dd> 
<dt>&quot;no_ors =&gt; 1&quot; (optional)</dt> 
<dd>When passed a true value, a newline character (in fact the value of &quot;ors&quot;) will not be appended to the statement sent to the device.</dd> 
<dt>&quot;match =&gt; $name | $regexpref | \@names_and_regexprefs&quot; (optional)</dt> 
<dd>Allows this command (only) to complete with a custom match, which must be one or more of either the name of a loaded phrasebook Prompt or your own regular expression reference (&quot;qr//&quot;). The module updates the current prompt to be the same value on a successful match.</dd>
</dl>
<p>In scalar context the &quot;last_response&quot; is returned (see below). In list context the gathered response is returned as a list of lines. In both cases your local platform's newline character will end all lines.</p> <h3>macro( $macro_name, \%options? )</h3>
<p>Execute the commands contained within the named Macro, which must be loaded from a Phrasebook. Options to control the output, including variables for substitution into the Macro, are passed in the %options hash reference.</p>
<p>The following options are supported:</p>
<dl> 
<dt>&quot;params =&gt; \@values&quot; (optional)</dt> 
<dd>If the Macro contains commands using &quot;sprintf&quot; Format variables then the corresponding parameters must be passed in this value as an array reference. <p>Values are consumed from the provided array reference and passed to the &quot;send&quot; commands in the Macro in order, as needed. An exception will be thrown if there are insufficient parameters.</p> </dd> 
<dt>&quot;timeout =&gt; $seconds&quot; (optional)</dt> 
<dd>Sets a value of &quot;timeout&quot; for the Transport local to this call of &quot;macro&quot;, that overrides whatever is set in the Transport, or the default of 10 seconds.</dd>
</dl>
<p>An exception will be thrown if the Match statements in the Macro are not successful against the output returned from the device. This is based on the value of &quot;timeout&quot;, which controls how long the module waits for matching output.</p>
<p>In scalar context the &quot;last_response&quot; is returned (see below). In list context the gathered response is returned as a list of lines. In both cases your local platform's newline character will end all lines.</p> <h3>last_response</h3>
<p>Returns the gathered output after issuing the last recent &quot;send&quot; command within the most recent &quot;cmd&quot; or &quot;prompt&quot;. That is, you get the output from the last command sent to the connected device.</p>
<p>In scalar context all data is returned. In list context the gathered response is returned as a list of lines. In both cases your local platform's newline character will end all lines.</p> <h3>last_actionset</h3>
<p>Returns the complete ActionSet that was constructed from the most recent &quot;macro&quot; or &quot;cmd&quot; execution. This will be a sequence of Actions that correspond to &quot;send&quot; and &quot;match&quot; statements.</p>
<p>In the case of a Macro these directly relate to the contents of your Phrasebook, with the possible addition of &quot;match&quot; statements added automatically. In the case of a &quot;cmd&quot; execution, an &quot;anonymous&quot; Macro is constructed which consists of a single &quot;send&quot; and a single &quot;match&quot;.</p> <h2>COMPOSITION</h2>
<p>See the following for further interface details:</p>
<dl> 
<dt>•</dt> 
<dd>Net::CLI::Interact::Role::Prompt</dd>
</dl>
