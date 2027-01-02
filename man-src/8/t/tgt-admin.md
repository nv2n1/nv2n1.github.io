---
title: "tgt-admin(8)"
name: "tgt-admin"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tgt-admin/"
description: "tgt-admin – Linux SCSI Target Configuration Tool"
---

<p>tgt-admin – Linux SCSI Target Configuration Tool</p> <h2>SYNOPSIS</h2>
<pre><code>tgt-admin [-e --execute] [--delete &lt;value&gt;] [--offline &lt;value&gt;] [--ready &lt;value&gt;] [-s --show] [-C --control-port &lt;NNNN&gt;] [-c --conf &lt;file&gt;] [--ignore-errors] [-f --force] [-p --pretend] [--dump] [-v --verbose] [-h --help]</code></pre><h2>DESCRIPTION</h2>
<p>tgt-admin is a utility which allows a persistent configuration of targets and luns. It uses tgtadm commands to create, delete and show targets.</p> <h2>OPTIONS</h2>
<p><b>-e, --execute</b></p>
<p>Read /etc/tgt/targets.conf and execute tgtadm commands. If the target already exists, it won't be processed. See --update.</p>
<p><b>-d, --delete &lt;value&gt;</b></p>
<p>Delete all or selected targets. The target will be deleted only if it's not used (no initiator is connected to it).</p><p>If you want to delete targets which are in use, you have to add the &quot;--force&quot; flag.</p>
 <pre>Example usage:
    --delete ALL            - delete all targets
    --delete tid=4          - delete target 4
                              (target with tid 4)
    --delete iqn.2008-08.com.example:some.target
                            - delete this target
	      </pre>  <p><b>--offline</b></p>
<p>Put all or selected targets in offline state.</p> <pre>Example usage:
    --offline ALL           - offline all targets
    --offline tid=4         - offline target 4
                              (target with tid 4)
    --offline iqn.2008-08.com.example:some.target
                            - offline this target
	      </pre>  <p><b>--ready</b></p>
<p>Put all or selected targets in ready state.</p> <pre>Example usage:
    --ready ALL             - ready all targets
    --ready tid=4           - ready target 4
                              (target with tid 4)
    --ready iqn.2008-08.com.example:some.target
                            - ready this target
	    </pre>  <p><b>--update &lt;value&gt;</b></p>
<p>Update all or selected targets. The target will be updated only if it's not used (no initiator is connected to it).</p><p>If you want to update targets which are in use, you have to add &quot;--force&quot; flag.</p>
 <pre>Example usage:
    --update ALL             - ready all targets
    --update tid=4           - ready target 4
                               (target with tid 4)
    --update iqn.2008-08.com.example:some.target
                             - update this target
	    </pre>  <p><b>-s, --show</b></p>
<p>Show all the targets.</p>
<p><b>-C, --control-port &lt;NNNN&gt;</b></p>
<p>It is possible to run multiple concurrent instances of tgtd on a host. This argument is used to control which instance the tgt-admin command will operate on.</p>
<p><b>-c, --conf &lt;configuration file&gt;</b></p>
<p>Specify an alternative configuration file instead of /etc/tgt/targets.conf, which is the default.</p>
<p><b>--ignore-errors</b></p>
<p>Continue even if tgtadm exits with non-zero code.</p>
<p><b>-f, --force</b></p>
<p>Force some operations even if the target is in use.</p>
<p><b>-p, --pretend</b></p>
<p>Only print tgtadm options which would be used; don't execute any actions. Assumes -v.</p>
<p><b>--dump</b></p>
<p>Dump current tgtd configuration. Note: does not include detailed parameters, like write caching.</p>
<p><b>-v, --verbose</b></p>
<p>Increase verbosity (show tgtadm commands used).</p>
<p><b>-h, --help</b></p>
<p>Display a list of available options and exit.</p> <h2>FILES</h2>
<p><b>/etc/tgt/targets.conf</b></p>
<p>Configuration file for tgt-admin.</p>
<p><b>/usr/share/doc/tgt/examples/targets.conf.example</b></p>
<p>Example configuration file for tgt-admin.</p> <h2>SEE ALSO</h2>
<p>targets.conf(5), tgtd(8), tgtadm(8), tgtimg(8), tgt-setup-lun(8). <b>https://github.com/fujita/tgt</b></p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;stgt@vger.kernel.org&gt;</p>
