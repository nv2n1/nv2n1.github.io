---
title: "OpenDBX_Stmt(3)"
name: "opendbx_stmt"
section: "3"
letter: "o"
url: "/docs/linux/man/3-opendbx_stmt/"
description: "OpenDBX::Stmt – Statement object."
---

<p>OpenDBX::Stmt – Statement object.</p>
 <h2>SYNOPSIS</h2>
<h3>Public Types</h3><p>enum Type Statement objects which can be created.</p><h3>Public Member Functions</h3><p>Result execute () throw ( std::exception ) Executes a statement and returns a Result instance. Stmt &amp; operator= (const Stmt &amp;ref) throw () Assigns a statement instance to another one. Stmt (const Stmt &amp;ref) throw () Copy constructor. ~Stmt () throw () Destroys the statement instance if no other references exist.</p><h3>Protected Member Functions</h3><p>Stmt () throw () Default constructor. Stmt (Stmt_Iface *impl) throw ( std::exception ) Creates a statement instance.</p><h2>Detailed Description</h2>
<p>Statement object.</p>

<p><b>Author</b></p>
<p>Norbert Sendetzky norbert@linuxnetworks.de</p>
<p><b>Version</b></p>
<p>1.0</p> <h2>Member Enumeration Documentation</h2> <h3>enum <b>OpenDBX::Stmt::Type</b></h3>
<p>Statement objects which can be created. Currently, only simple processing of statements is supported which means that the statement sent to the database server consists of the statement and the parameters in text form. Later on, also prepared statements will be available which separates parsing and execution with different parameters.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>OpenDBX::Stmt::Stmt () [inline], [protected]</h3>
<p>Default constructor. The default constructor isn't part of the public interface as the object must not be created manually. Instead, the <b>Conn::create()</b> method is a factory for instances of the <b>Stmt</b> class.</p>

<p><b>Returns</b></p>
<p>Statement instance</p> <h3>OpenDBX::Stmt::Stmt (Stmt_Iface * impl)std::exception [protected]</h3>
<p>Creates a statement instance. The constructor isn't part of the public interface as the object must not be created manually. Instead, the <b>Conn::create()</b> method is a factory for instances of the <b>Stmt</b> class.</p>

<p><b>Parameters</b></p>
<p><i>impl</i> Pointer to private implementation</p>
<p><b>Exceptions</b></p>
<p><i>std::exception</i> If an error occures</p>
<p><b>Returns</b></p>
<p>Statement instance</p> <h3>OpenDBX::Stmt::~Stmt ()</h3>
<p>Destroys the statement instance if no other references exist. Each statement object uses a reference counter to remember if the internal variables are shared with other objects. If this isn't the case or if this object is the last one referencing the variables, the object is cleaned up and the allocated memory freed.</p> <h3>OpenDBX::Stmt::Stmt (const Stmt &amp; ref)</h3>
<p>Copy constructor. Enables the transfer of the internal state of an object <i>ref</i> of the same type to this object. Both objects share the same variables and the reference counter afterwards. The reference counter is incremented each time an object is copied and will be decremented if it is destroyed.</p>

<p><b>Parameters</b></p>
<p><i>ref</i> Original statement object instance</p> <h2>Member Function Documentation</h2> <h3><b>Result</b> OpenDBX::Stmt::execute ()std::exception</h3>
<p>Executes a statement and returns a <b>Result</b> instance. Sends the necessary data to the database server which will execute the statement and return one or more result sets afterwards. The result sets can be fetched via the returned <b>Result</b> object.</p>

<p><b>Returns</b></p>
<p><b>Result</b> instance</p>
<p><b>Exceptions</b></p>
<p><i></i><b>OpenDBX::Exception</b><i></i><b> If the underlying database library returns an error</b></p>
<p><b>See also</b></p>
<p><b>Result</b></p> <h3><b>Stmt</b> &amp; OpenDBX::Stmt::operator= (const <b>Stmt</b> &amp; ref)</h3>
<p>Assigns a statement instance to another one. Assigns the internal state of an object <i>ref</i> of the same type to this object. Both objects share the same variables and the reference counter afterwards. The reference counter is incremented each time an object is copied and will be decremented if it is destroyed.</p>

<p><b>Parameters</b></p>
<p><i>ref</i> <b>Stmt</b> instance</p>
<p><b>Returns</b></p>
<p>Statement reference of this instance</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for opendbx from the source code.</p>
