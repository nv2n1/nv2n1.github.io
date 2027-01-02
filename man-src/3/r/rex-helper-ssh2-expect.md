---
title: "Rex::Helper::SSH2::Expect(3)"
name: "rex-helper-ssh2-expect"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-helper-ssh2-expect/"
description: "Rex::Helper::SSH2::Expect – An Expect like module for Net::SSH2"
---

<p>Rex::Helper::SSH2::Expect – An Expect like module for Net::SSH2</p> <h2>DESCRIPTION</h2>
<p>This is a module to have expect like features for Net::SSH2. This is the first version of this module. Please report bugs at GitHub &lt;https://github.com/krimdomu/net-ssh2-expect&gt;</p> <h2>DEPENDENCIES</h2>
<dl> 
<dt>•</dt> 
<dd>Net::SSH2</dd>
</dl> <h2>SYNOPSIS</h2>
<pre><code> use Rex::Helper::SSH2::Expect;
 my $exp = Rex::Helper::SSH2::Expect-&gt;new($ssh2);
 $exp-&gt;spawn("passwd");
 $exp-&gt;expect($timeout, [
                  qr/Enter new UNIX password:/ =&gt; sub {
                                          my ($exp, $line) = @_;
                                          $exp-&gt;send($new_password);
                                        }
                ],
                [
                  qr/Retype new UNIX password:/ =&gt; sub {
                                          my ($exp, $line) = @_;
                                          $exp-&gt;send($new_password);
                                        }
                ],
                [
                  qr/passwd: password updated successfully/ =&gt; sub {
                                                  my ($exp, $line) = @_;
                                                  $exp-&gt;hard_close;
                                                }
                ]);</code></pre><h2>CLASS METHODS</h2> <h3>new($ssh2)</h3>
<p>Constructor: You need to parse an connected Net::SSH2 Object.</p> <h3>log_stdout(0|1)</h3>
<p>Log on STDOUT.</p> <h3>log_file($file)</h3>
<p>Log everything to a file. $file can be a filename, a filehandle or a subRef.</p> <h3>spawn($command, @parameters)</h3>
<p>Spawn $command with @parameters as parameters.</p> <h3><b>soft_close()</b></h3>
<p>Currently only an alias to <b>hard_close()</b>;</p> <h3><b>hard_close()</b>;</h3>
<p>Stops the execution of the process.</p> <h3>expect($timeout, @match_patters)</h3>
<p>This method controls the execution of your process.</p> <h3>send($string)</h3>
<p>Send a string to the running command.</p>
