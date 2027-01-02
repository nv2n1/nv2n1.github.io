---
title: "UR::Service::RPC::Executer(3)"
name: "ur-service-rpc-executer"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-service-rpc-executer/"
description: "UR::Service::RPC::Executer – Base class for modules implementing RPC executers"
---

<p>UR::Service::RPC::Executer – Base class for modules implementing RPC executers</p> <h2>DESCRIPTION</h2>
<p>This class is an abstract base class used to implement RPC executers. That is, modules meant to have their methods called from another process, and have the results passed back to the original caller. The communication happens over a read-write filehandle such as a socket by passing UR::Service::RPC::Message objects back and forth.</p>
<p>Executors are subordinate to a UR::Service::RPC::Server object which handles decoding the message passed over the socket, calling the method on the correct executor in the right context, and returning the result back through the file handle.</p> <h2>PROPERTIES</h2>
<dl> 
<dt>fh =&gt; IO::Handle</dt> 
<dd>File handle messages are received on and responses are sent to</dd> 
<dt>use_sigio =&gt; Boolean</dt> 
<dd>If true, the Server will set up a callback on the IO signal to handle execution, so the Server does not need to block in <b>loop()</b>.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>authenticate</dt> 
<dd> <pre>  $bool = $exec-&gt;authenticate($msg);
    </pre> <p>This is called by <b>execute()</b> after the message object is deserialized from the filehandle. The default implementation just returns true. Subclasses can override this to examine the UR::Service::RPC::Message object and return true or fale whether it should allow or disallow execution. If authentication fails, the Executor should modify the Message object in-place with a proper return value and exception.</p> </dd> 
<dt>execute</dt> 
<dd> <pre>  $exec-&gt;execute();
    </pre> <p>Called when the Server detects data is available to read on its file handle. It deserializes the message and calls authenticate. If authentication fails, it immediately passes the message object back to the caller.</p> <p>If authentication succeeds, it calls the appropriate method in the Executor package, and creates a new Message object with the return value to pass back to the caller.</p> </dd> 
<dt>close_connection</dt> 
<dd> <pre>  $exec-&gt;close_connection();
    </pre> <p>Called by <b>execute()</b> when it detects that the file handle has closed.</p> </dd>
</dl>
<p>Derived classes should define additional methods that then become callable by <b>execute()</b>.</p> <h2>SEE ALSO</h2>
<p>UR::Service::RPC::Server, UR::Service::RPC::Message</p>
