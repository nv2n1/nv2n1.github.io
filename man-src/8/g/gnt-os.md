---
title: "gnt-os(8)"
name: "gnt-os"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gnt-os/"
description: "gnt-os – Instance operating system administration"
---

<p>gnt-os - Instance operating system administration</p> <h2>Synopsis</h2>
<pre><code>gnt-os {command} [arguments...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gnt-os</b> is used for managing the list of available operating system flavours for the instances in the Ganeti cluster.</p> <h2>COMMANDS</h2> <h3>LIST</h3>
<p><b>list</b> [--no-headers]</p>
<p>Gives the list of available/supported OS to use in the instances. When creating the instance you can give the OS-name as an option.</p>
<p>Note that hidden or blacklisted OSes are not displayed by this command, use <b>diagnose</b> for showing those.</p> <h3>DIAGNOSE</h3>
<p><b>diagnose</b></p>
<p>This command will help you see why an installed OS is not available in the cluster. The <b>list</b> command shows only the OS-es that the cluster sees available on all nodes. It could be that some OS is missing from a node, or is only partially installed, and this command will show the details of all the OSes and the reasons they are or are not valid.</p> <h3>INFO</h3>
<p><b>info</b> {<i>OS</i>}</p>
<p>This command will list detailed information about each OS available in the cluster, including its validity status, the supported API versions, the supported parameters and variants (if any), and their documentation, etc. If an <i>OS</i> name is given, then only the specified OS details will be shown.</p>
<p>Note that this command besides the information about the given OS(es), shows detailed information about the given available/supported OS variant(s), in terms of the modified per-OS hypervisor parameters and the modified per-OS parameters passed to the OS install scripts.</p>
<p>For the list of the available OSes use <b>list</b>. Also, see <b>modify</b> for a description of how to modify the parameters for a specific operating system.</p> <h3>MODIFY</h3>
<p><b>modify</b> [--submit] [--print-jobid]</p>
<p>[ [ -O | --os-parameters ] =*option*=*value*]</p>
<p>[ --os-parameters-private=*option*=*value*]</p>
<p>[-H <i>HYPERVISOR</i>:option=*value*[,...]]</p>
<p>[--hidden=*yes|no*] [\--blacklisted=*yes|no*]</p>
<p>{<i>OS</i>}</p>
<p>This command will allow you to modify OS parameters.</p>
<p>To modify the per-OS hypervisor parameters (which override the global hypervisor parameters), you can run modify -H with the same syntax as in <b>gnt-cluster init</b> to override default hypervisor parameters of the cluster for specified <i>OS</i> argument.</p>
<p>To modify the parameters passed to the OS install scripts, use the <b>--os-parameters</b> option. If the value of the parameter should not be saved to logs, use <b>--os-parameters-private</b> <i>and</i> make sure that no Ganeti daemon or program is running in debug mode. <b>ganeti-luxid</b> in particular will issue a warning at startup time if ran in debug mode.</p>
<p>To modify the hidden and blacklisted states of an OS, pass the options --hidden <i>yes|no</i>, or respectively --blacklisted .... The 'hidden' state means that an OS won't be listed by default in the OS list, but is available for installation. The 'blacklisted' state means that the OS is not listed and is also not allowed for new instance creations (but can be used for reinstalling old instances).</p>
<p>Note: The given operating system doesn't have to exist. This allows preseeding the settings for operating systems not yet known to <b>gnt-os</b>.</p>
<p>See <b>ganeti</b>(7) for a description of --submit and other common options.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the <a href="https://github.com/ganeti/ganeti/issues">project's issue tracker</a> or contact the developers using the Ganeti mailing list.</p> <h2>SEE ALSO</h2>
<p>Ganeti overview and specifications: <b>ganeti</b>(7) (general overview), <b>ganeti-os-interface</b>(7) (guest OS definitions), <b>ganeti-extstorage-interface</b>(7) (external storage providers).</p>
<p>Ganeti commands: <b>gnt-cluster</b>(8) (cluster-wide commands), <b>gnt-job</b>(8) (job-related commands), <b>gnt-node</b>(8) (node-related commands), <b>gnt-instance</b>(8) (instance commands), <b>gnt-os</b>(8) (guest OS commands), <b>gnt-storage</b>(8) (storage commands), <b>gnt-group</b>(8) (node group commands), <b>gnt-backup</b>(8) (instance import/export commands), <b>gnt-debug</b>(8) (debug commands).</p>
<p>Ganeti daemons: <b>ganeti-watcher</b>(8) (automatic instance restarter), <b>ganeti-cleaner</b>(8) (job queue cleaner), <b>ganeti-noded</b>(8) (node daemon), <b>ganeti-rapi</b>(8) (remote API daemon).</p>
<p>Ganeti htools: <b>htools</b>(1) (generic binary), <b>hbal</b>(1) (cluster balancer), <b>hspace</b>(1) (capacity calculation), <b>hail</b>(1) (IAllocator plugin), <b>hscan</b>(1) (data gatherer from remote clusters), <b>hinfo</b>(1) (cluster information printer), <b>mon-collector</b>(7) (data collectors interface).</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006-2015 Google Inc. All rights reserved.</p>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<p>1. Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</p>
<p>2. Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</p>
<p>THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS &quot;AS IS&quot; AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
