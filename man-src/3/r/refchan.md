---
title: "refchan(3)"
name: "refchan"
section: "3"
letter: "r"
url: "/docs/linux/man/3-refchan/"
description: "refchan – command handler API of reflected channels"
---

<p>refchan – command handler API of reflected channels</p> <h2>SYNOPSIS</h2>
<p>cmdPrefix option ?arg arg ...?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The Tcl-level handler for a reflected channel has to be a command with subcommands (termed an <i>ensemble</i>, as it is a command such as that created by <b>namespace ensemble</b> <b>create</b>, though the implementation of handlers for reflected channel <i>is not</i> tied to <b>namespace</b> <b>ensemble</b>s in any way; see <b>EXAMPLE</b> below for how to build an <b>oo::class</b> that supports the API). Note that <i>cmdPrefix</i> is whatever was specified in the call to <b>chan create</b>, and may consist of multiple arguments; this will be expanded to multiple words in place of the prefix.</p>
<p>Of all the possible subcommands, the handler <i>must</i> support <b>initialize</b>, <b>finalize</b>, and <b>watch</b>. Support for the other subcommands is optional.</p> <h3>MANDATORY SUBCOMMANDS</h3>
<dl> 
<dt><i>cmdPrefix </i><b>initialize </b><i>channelId mode</i></dt> 
<dd>An invocation of this subcommand will be the first call the <i>cmdPrefix</i> will receive for the specified new <i>channelId</i>. It is the responsibility of this subcommand to set up any internal data structures required to keep track of the channel and its state.</dd>
</dl> <p>The return value of the method has to be a list containing the names of all subcommands supported by the <i>cmdPrefix</i>. This also tells the Tcl core which version of the API for reflected channels is used by this command handler.</p>
<p>Any error thrown by the method will abort the creation of the channel and no channel will be created. The thrown error will appear as error thrown by <b>chan create</b>. Any exception other than an <b>error</b> (e.g., <b>break</b>, etc.) is treated as (and converted to) an error.</p>
<p><b>Note:</b> If the creation of the channel was aborted due to failures here, then the <b>finalize</b> subcommand will not be called.</p>
<p>The <i>mode</i> argument tells the handler whether the channel was opened for reading, writing, or both. It is a list containing any of the strings <b>read</b> or <b>write</b>. The list may be empty, but will usually contain at least one element.</p>
<p>The subcommand must throw an error if the chosen mode is not supported by the <i>cmdPrefix</i>.</p> <dl> 
<dt><i>cmdPrefix </i><b>finalize </b><i>channelId</i></dt> 
<dd>An invocation of this subcommand will be the last call the <i>cmdPrefix</i> will receive for the specified <i>channelId</i>. It will be generated just before the destruction of the data structures of the channel held by the Tcl core. The command handler <i>must not</i> access the <i>channelId</i> anymore in no way. Upon this subcommand being called, any internal resources allocated to this channel must be cleaned up.</dd>
</dl> <p>The return value of this subcommand is ignored.</p>
<p>If the subcommand throws an error the command which caused its invocation (usually <b>chan close</b>) will appear to have thrown this error. Any exception beyond <b>error</b> (e.g., <b>break</b>, etc.) is treated as (and converted to) an error.</p>
<p>This subcommand is not invoked if the creation of the channel was aborted during <b>initialize</b> (See above).</p> <dl> 
<dt><i>cmdPrefix </i><b>watch </b><i>channelId eventspec</i></dt> 
<dd>This subcommand notifies the <i>cmdPrefix</i> that the specified <i>channelId</i> is interested in the events listed in the <i>eventspec</i>. This argument is a list containing any of <b>read</b> and <b>write</b>. The list may be empty, which signals that the channel does not wish to be notified of any events. In that situation, the handler should disable event generation completely.</dd>
</dl> <p><b>Warning:</b> Any return value of the subcommand is ignored. This includes all errors thrown by the subcommand, <b>break</b>, <b>continue</b>, and custom return codes.</p>
<p>This subcommand interacts with <b>chan postevent</b>. Trying to post an event which was not listed in the last call to <b>watch</b> will cause <b>chan postevent</b> to throw an error.</p> <h3>OPTIONAL SUBCOMMANDS</h3>
<dl> 
<dt><i>cmdPrefix </i><b>read </b><i>channelId count</i></dt> 
<dd>This <i>optional</i> subcommand is called when the user requests data from the channel <i>channelId</i>. <i>count</i> specifies how many <i>bytes</i> have been requested. If the subcommand is not supported then it is not possible to read from the channel handled by the command.</dd>
</dl> <p>The return value of this subcommand is taken as the requested data <i>bytes</i>. If the returned data contains more bytes than requested, an error will be signaled and later thrown by the command which performed the read (usually <b>gets</b> or <b>read</b>). However, returning fewer bytes than requested is acceptable.</p>
<p>Note that returning nothing (0 bytes) is a signal to the higher layers that <b>EOF</b> has been reached on the channel. To signal that the channel is out of data right now, but has not yet reached <b>EOF</b>, it is necessary to throw the error &quot;EAGAIN&quot;, i.e. to either</p>
 <pre>return -code error EAGAIN</pre>
<p>or</p>
<pre>error EAGAIN</pre> <p>For extensibility any error whose value is a negative integer number will cause the higher layers to set the C-level variable &quot;<b>errno</b>&quot; to the absolute value of this number, signaling a system error. However, note that the exact mapping between these error numbers and their meanings is operating system dependent.</p>
<p>For example, while on Linux both</p>
 <pre>return -code error -11</pre>
<p>and</p>
<pre>error -11</pre> <p>are equivalent to the examples above, using the more readable string &quot;EAGAIN&quot;, this is not true for BSD, where the equivalent number is -35.</p>
<p>The symbolic string however is the same across systems, and internally translated to the correct number. No other error value has such a mapping to a symbolic string.</p>
<p>If the subcommand throws any other error, the command which caused its invocation (usually <b>gets</b>, or <b>read</b>) will appear to have thrown this error. Any exception beyond <b>error</b>, (e.g., <b>break</b>, etc.) is treated as and converted to an error.</p> <dl> 
<dt><i>cmdPrefix </i><b>write </b><i>channelId data</i></dt> 
<dd>This <i>optional</i> subcommand is called when the user writes data to the channel <i>channelId</i>. The <i>data</i> argument contains <i>bytes</i>, not characters. Any type of transformation (EOL, encoding) configured for the channel has already been applied at this point. If this subcommand is not supported then it is not possible to write to the channel handled by the command.</dd>
</dl> <p>The return value of the subcommand is taken as the number of bytes written by the channel. Anything non-numeric will cause an error to be signaled and later thrown by the command which performed the write. A negative value implies that the write failed. Returning a value greater than the number of bytes given to the handler, or zero, is forbidden and will cause the Tcl core to throw an error.</p>
<p>To signal that the channel is not able to accept data for writing right now, it is necessary to throw the error &quot;EAGAIN&quot;, i.e. to either</p>
 <pre>return -code error EAGAIN</pre>
<p>or</p>
<pre>error EAGAIN</pre> <p>For extensibility any error whose value is a negative integer number will cause the higher layers to set the C-level variable &quot;<b>errno</b>&quot; to the absolute value of this number, signaling a system error. However, note that the exact mapping between these error numbers and their meanings is operating system dependent.</p>
<p>For example, while on Linux both</p>
 <pre>return -code error -11</pre>
<p>and</p>
<pre>error -11</pre> <p>are equivalent to the examples above, using the more readable string &quot;EAGAIN&quot;, this is not true for BSD, where the equivalent number is -35.</p>
<p>The symbolic string however is the same across systems, and internally translated to the correct number. No other error value has such a mapping to a symbolic string.</p>
<p>If the subcommand throws any other error the command which caused its invocation (usually <b>puts</b>) will appear to have thrown this error. Any exception beyond <b>error</b> (e.g., <b>break</b>, etc.) is treated as and converted to an error.</p> <dl> 
<dt><i>cmdPrefix </i><b>seek </b><i>channelId offset base</i></dt> 
<dd>This <i>optional</i> subcommand is responsible for the handling of <b>chan seek</b> and <b>chan tell</b> requests on the channel <i>channelId</i>. If it is not supported then seeking will not be possible for the channel.</dd>
</dl> <p>The <i>base</i> argument is the same as the equivalent argument of the builtin <b>chan seek</b>, namely:</p>
<dl> 
<dt><b>start</b></dt> 
<dd>Seeking is relative to the beginning of the channel.</dd> 
<dt><b>current</b></dt> 
<dd>Seeking is relative to the current seek position.</dd> 
<dt><b>end</b></dt> 
<dd>Seeking is relative to the end of the channel.</dd>
</dl>
<p>The <i>offset</i> is an integer number specifying the amount of <b>bytes</b> to seek forward or backward. A positive number should seek forward, and a negative number should seek backward. A channel may provide only limited seeking. For example sockets can seek forward, but not backward.</p>
<p>The return value of the subcommand is taken as the (new) location of the channel, counted from the start. This has to be an integer number greater than or equal to zero. If the subcommand throws an error the command which caused its invocation (usually <b>chan seek</b>, or <b>chan tell</b>) will appear to have thrown this error. Any exception beyond <b>error</b> (e.g., <b>break</b>, etc.) is treated as and converted to an error.</p>
<p>The offset/base combination of 0/<b>current</b> signals a <b>chan tell</b> request, i.e., seek nothing relative to the current location, making the new location identical to the current one, which is then returned.</p> <dl> 
<dt><i>cmdPrefix </i><b>configure </b><i>channelId option value</i></dt> 
<dd>This <i>optional</i> subcommand is for setting the type-specific options of channel <i>channelId</i>. The <i>option</i> argument indicates the option to be written, and the <i>value</i> argument indicates the value to set the option to.</dd>
</dl> <p>This subcommand will never try to update more than one option at a time; that is behavior implemented in the Tcl channel core.</p>
<p>The return value of the subcommand is ignored.</p>
<p>If the subcommand throws an error the command which performed the (re)configuration or query (usually <b>fconfigure</b> or <b>chan configure</b>) will appear to have thrown this error. Any exception beyond <b>error</b> (e.g., <b>break</b>, etc.) is treated as and converted to an error.</p> <dl> 
<dt><i>cmdPrefix </i><b>cget </b><i>channelId option</i></dt> 
<dd>This <i>optional</i> subcommand is used when reading a single type-specific option of channel <i>channelId</i>. If this subcommand is supported then the subcommand <b>cgetall</b> must be supported as well.</dd>
</dl> <p>The subcommand should return the value of the specified <i>option</i>.</p>
<p>If the subcommand throws an error, the command which performed the (re)configuration or query (usually <b>fconfigure</b> or <b>chan configure</b>) will appear to have thrown this error. Any exception beyond <i>error</i> (e.g., <b>break</b>, etc.) is treated as and converted to an error.</p> <dl> 
<dt><i>cmdPrefix </i><b>cgetall </b><i>channelId</i></dt> 
<dd>This <i>optional</i> subcommand is used for reading all type-specific options of channel <i>channelId</i>. If this subcommand is supported then the subcommand <b>cget</b> has to be supported as well.</dd>
</dl> <p>The subcommand should return a list of all options and their values. This list must have an even number of elements.</p>
<p>If the subcommand throws an error the command which performed the (re)configuration or query (usually <b>fconfigure</b> or <b>chan configure</b>) will appear to have thrown this error. Any exception beyond <b>error</b> (e.g., <b>break</b>, etc.) is treated as and converted to an error.</p> <dl> 
<dt><i>cmdPrefix </i><b>blocking </b><i>channelId mode</i></dt> 
<dd>This <i>optional</i> subcommand handles changes to the blocking mode of the channel <i>channelId</i>. The <i>mode</i> is a boolean flag. A true value means that the channel has to be set to blocking, and a false value means that the channel should be non-blocking.</dd>
</dl> <p>The return value of the subcommand is ignored.</p>
<p>If the subcommand throws an error the command which caused its invocation (usually <b>fconfigure</b> or <b>chan configure</b>) will appear to have thrown this error. Any exception beyond <b>error</b> (e.g., <b>break</b>, etc.) is treated as and converted to an error.</p> <h2>NOTES</h2>
<p>Some of the functions supported in channels defined in Tcl's C interface are not available to channels reflected to the Tcl level.</p>
<p>The function <b>Tcl_DriverGetHandleProc</b> is not supported; i.e., reflected channels do not have OS specific handles.</p>
<p>The function <b>Tcl_DriverHandlerProc</b> is not supported. This driver function is relevant only for stacked channels, i.e., transformations. Reflected channels are always base channels, not transformations.</p>
<p>The function <b>Tcl_DriverFlushProc</b> is not supported. This is because the current generic I/O layer of Tcl does not use this function anywhere at all. Therefore support at the Tcl level makes no sense either. This may be altered in the future (through extending the API defined here and changing its version number) should the function be used at some time in the future.</p> <h2>EXAMPLE</h2>
<p>This demonstrates how to make a channel that reads from a string.</p>
 <pre>oo::class create stringchan {
    variable data pos
    constructor {string {encoding {}}} {
        if {$encoding eq &quot;&quot;} {set encoding [encoding system]}
        set data [encoding convertto $encoding $string]
        set pos 0
    }
    method <b>initialize</b> {ch mode} {
        return &quot;initialize finalize watch read seek&quot;
    }
    method <b>finalize</b> {ch} {
        my destroy
    }
    method <b>watch</b> {ch events} {
        # Must be present but we ignore it because we do not
        # post any events
    }
    # Must be present on a readable channel
    method <b>read</b> {ch count} {
        set d [string range $data $pos [expr {$pos+$count-1}]]
        incr pos [string length $d]
        return $d
    }
    # This method is optional, but useful for the example below
    method <b>seek</b> {ch offset base} {
        switch $base {
            start {
                set pos $offset
            }
            current {
                incr pos $offset
            }
            end {
                set pos [string length $data]
                incr pos $offset
            }
        }
        if {$pos &lt; 0} {
            set pos 0
        } elseif {$pos &gt; [string length $data]} {
            set pos [string length $data]
        }
        return $pos
    }
}
# Now we create an instance...
set string &quot;The quick brown fox jumps over the lazy dog.\n&quot;
set ch [<b>chan create</b> read [stringchan new $string]]
puts [gets $ch];   # Prints the whole string
seek $ch -5 end;
puts [read $ch];   # Prints just the last word</pre> <h2>SEE ALSO</h2>
<p>chan(3tcl), transchan(3tcl)</p> <h2>KEYWORDS</h2>
<p>API, channel, ensemble, prefix, reflection</p>
