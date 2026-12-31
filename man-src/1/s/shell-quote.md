---

title: "shell-quote(1)"
name: "shell-quote"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shell-quote/"
description: "shell-quote – quote arguments for safe use, unmodified in a shell command"
---

<p>shell-quote – quote arguments for safe use, unmodified in a shell command</p> <h2>SYNOPSIS</h2>
<pre><code>shell-quote [switch]... arg...</code></pre><h2>DESCRIPTION</h2>
<p><b>shell-quote</b> lets you pass arbitrary strings through the shell so that they won't be changed by the shell. This lets you process commands or files with embedded white space or shell globbing characters safely. Here are a few examples.</p> <h2>EXAMPLES</h2>
<dl> 
<dt><b>ssh preserving args</b></dt> 
<dd>When running a remote command with ssh, ssh doesn't preserve the separate arguments it receives. It just joins them with spaces and passes them to &quot;$SHELL -c&quot;. This doesn't work as intended:  <pre>    ssh host touch 'hi there'           # fails
    </pre> <p>It creates 2 files, <i>hi</i> and <i>there</i>. Instead, do this:</p>  <pre>    cmd=`shell-quote touch 'hi there'`
    ssh host &quot;$cmd&quot;
    </pre> <p>This gives you just 1 file, <i>hi there</i>.</p> </dd> 
<dt><b>process find output</b></dt> 
<dd>It's not ordinarily possible to process an arbitrary list of files output by <b>find</b> with a shell script. Anything you put in $IFS to split up the output could legitimately be in a file's name. Here's how you can do it using <b>shell-quote</b>:  <pre>    eval set -- `find -type f -print0 | xargs -0 shell-quote --`
    </pre> </dd> 
<dt><b>debug shell scripts</b></dt> 
<dd><b>shell-quote</b> is better than <b>echo</b> for debugging shell scripts.  <pre>    debug() {
        [ -z &quot;$debug&quot; ] || shell-quote &quot;debug:&quot; &quot;$@&quot;
    }
    </pre> <p>With <b>echo</b> you can't tell the difference between &quot;debug 'foo bar'&quot; and &quot;debug foo bar&quot;, but with <b>shell-quote</b> you can.</p> </dd> 
<dt><b>save a command for later</b></dt> 
<dd><b>shell-quote</b> can be used to build up a shell command to run later. Say you want the user to be able to give you switches for a command you're going to run. If you don't want the switches to be re-evaluated by the shell (which is usually a good idea, else there are things the user can't pass through), you can do something like this:  <pre>    user_switches=
    while [ $# != 0 ]
    do
        case x$1 in
            x--pass-through)
                [ $# -gt 1 ] || die &quot;need an argument for $1&quot;
                user_switches=&quot;$user_switches &quot;`shell-quote -- &quot;$2&quot;`
                shift;;
            # process other switches
        esac
        shift
    done
    # later
    eval &quot;shell-quote some-command $user_switches my args&quot;
    </pre> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--debug</b></dt> 
<dd>Turn debugging on.</dd> 
<dt><b>--help</b></dt> 
<dd>Show the usage message and die.</dd> 
<dt><b>--version</b></dt> 
<dd>Show the version number and exit.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>The code is licensed under the GNU GPL. Check http://www.argon.org/~roderick/ or CPAN for updated versions.</p> <h2>AUTHOR</h2>
<p>Roderick Schertler &lt;roderick@argon.org&gt;</p>
