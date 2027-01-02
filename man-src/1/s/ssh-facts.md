---
title: "ssh-facts(1)"
name: "ssh-facts"
section: "1"
letter: "s"
url: "/docs/linux/man/1-ssh-facts/"
description: "ssh-facts – get some facts about the remote system"
---

<p>ssh-facts – get some facts about the remote system</p> <h2>SYNOPSIS</h2>
<pre><code>ssh-facts [user@]hostname</code></pre><h2>DESCRIPTION</h2>
<p>get some facts about the remote system</p>
<p>For further processing of the data <br/> you can use standard shell tools like awk, grep, sed <br/> or convert it to JSON with jo and then feed it to jq</p> <h2>EXAMPLES</h2>
<dl> 
<dt>ssh-facts 127.0.0.1</dt> 
 
<dt>ssh-facts 127.0.0.1 | grep ^OS_VERSION | awk -F'=' '{ print $2 }'</dt> 
 
<dt>ssh-facts 127.0.0.1 | jo -p</dt> 
 
<dt>ssh-facts 127.0.0.1 | jo | jq</dt> 
 
<dt>ssh-facts 127.0.0.1 | jo | jq .OS_VERSION</dt> 

</dl>
