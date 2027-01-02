---
title: "OpenDBX_Lob(3)"
name: "opendbx_lob"
section: "3"
letter: "o"
url: "/docs/linux/man/3-opendbx_lob/"
description: "OpenDBX::Lob – Handling large objects if supported by the database."
---

<p>OpenDBX::Lob – Handling large objects if supported by the database.</p>
 <h2>SYNOPSIS</h2>
<h3>Public Member Functions</h3><p>void close () throw ( std::exception ) Closes the large object and commits the changes. Lob (const Lob &amp;ref) throw () Copy constructor. Lob &amp; operator= (const Lob &amp;ref) throw () Assign large object instance to another one. ssize_t read (void *buffer, size_t buflen) throw ( std::exception ) Reads content from large object into the buffer. ssize_t write (void *buffer, size_t buflen) throw ( std::exception ) Writes data from the buffer into the large object. ~Lob () throw () Destroy large object instance if no other references exist.</p><h3>Protected Member Functions</h3><p>Lob () throw () Default constructor. Lob (Lob_Iface *impl) throw ( std::exception ) Create large object instance.</p><h2>Detailed Description</h2>
<p>Handling large objects if supported by the database.</p>

<p><b>Author</b></p>
<p>Norbert Sendetzky norbert@linuxnetworks.de</p>
<p><b>Version</b></p>
<p>1.0</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>OpenDBX::Lob::Lob () [inline], [protected]</h3>
<p>Default constructor. The default constructor isn't part of the public interface as the object must not be created manually. Instead, the <b>Result::getLob()</b> method is a factory for instances of the large object class.</p>

<p><b>Returns</b></p>
<p><b>Lob</b> instance</p> <h3>OpenDBX::Lob::Lob (Lob_Iface * impl)std::exception [protected]</h3>
<p>Create large object instance. The constructor isn't part of the public interface as the object must not be created manually. Instead, the <b>Result::getLob()</b> method is a factory for instances of the large object class.</p>

<p><b>Parameters</b></p>
<p><i>impl</i> Pointer to private implementation</p>
<p><b>Returns</b></p>
<p><b>Lob</b> instance</p>
<p><b>Exceptions</b></p>
<p><i>std::exception</i> If an error occures</p> <h3>OpenDBX::Lob::~Lob ()</h3>
<p>Destroy large object instance if no other references exist. Each large object uses a reference counter to remember if the internal variables are shared with other objects. If this isn't the case or if this object is the last one referencing the variables, the object is cleanup up and the allocated memory freed.</p> <h3>OpenDBX::Lob::Lob (const Lob &amp; ref)</h3>
<p>Copy constructor. Enables the transfer of the internal state of an object <i>ref</i> of the same type to this object. Both objects share the same variables and the reference counter afterwards. The reference counter is incremented each time an object is copied and will be decremented if it is destroyed.</p>

<p><b>Parameters</b></p>
<p><i>ref</i> Original large object instance</p> <h2>Member Function Documentation</h2> <h3>void OpenDBX::Lob::close ()std::exception</h3>
<p>Closes the large object and commits the changes. After reading from or writing new content into the large object, it should be closed to commit changes to the disk and clean up the resources. If this isn't done, the destructor of the object tries to close the large object automatically, but there's no guarantee it was successful as the destructor doesn't throw an exception in case of an error. Therefore, it's highly recommended to call this method once when you don't need the object any more.</p>

<p><b>Exceptions</b></p>
<p><i></i><b>OpenDBX::Exception</b><i></i><b> If the underlying database library returns an error</b></p> <h3><b>Lob</b> &amp; OpenDBX::Lob::operator= (const <b>Lob</b> &amp; ref)</h3>
<p>Assign large object instance to another one. Assigns the internal state of an object <i>ref</i> of the same type to this object. Both objects share the same variables and the reference counter afterwards. The reference counter is incremented each time an object is copied and will be decremented if it is destroyed.</p>

<p><b>Parameters</b></p>
<p><i>ref</i> Large object instance</p>
<p><b>Returns</b></p>
<p>Large object reference of this instance</p> <h3>ssize_t OpenDBX::Lob::read (void * buffer, size_t buflen)std::exception</h3>
<p>Reads content from large object into the buffer. To get the content of a large object, this method fetches the data in one or more pieces from the server and stores it into the user supplied buffer. The first call to <b>read()</b> will return the bytes from the beginning. The second and all other calls will store subsequent parts of the large object content into the buffer until the end of the data is reached. To reread the content a second time, you have to close the large object handle and reopen it again as some databases provide no way to reposition the internal file position indicator for the stream. The large object content fetched from the server is stored into the user supplied <i>buffer</i> up to <i>buflen</i> bytes.</p>

<p>The method returns the number of bytes placed into <i>buffer</i>, which may be up to <i>buflen</i> bytes. If the end of the content is reached and no more data is available, the return value will be 0 (zero).</p>

<p><b>Parameters</b></p>
<p><i>buffer</i> Pointer to a byte array where the data should be written to
<br/>
<i>buflen</i> Length of the given buffer in bytes</p>
<p><b>Returns</b></p>
<p>Number of bytes written into the buffer</p>
<p><b>Exceptions</b></p>
<p><i></i><b>OpenDBX::Exception</b><i></i><b> If the underlying database library returns an error</b></p> <h3>ssize_t OpenDBX::Lob::write (void * buffer, size_t buflen)std::exception</h3>
<p>Writes data from the buffer into the large object. It sends the data supplied in buffer to the server for storing it inside the large object. The function can be called more than once to add subsequent parts of the content to the object. If it isn't a new or empty object, the existing data will be overwritten and truncated to the new size. It's not possible to update only parts of the content as some databases doesn't support to position the internal file position indicator. The data which should be send to the server is read from <i>buffer</i> up to <i>buflen</i> bytes.</p>

<p>The method returns the number of bytes read from <i>buffer</i> and sent to the database server, which may be up to <i>buflen</i> bytes. It isn't guaranteed that the complete chunk was sent to the server, so the returned size may be less than the value in <i>buflen</i>.</p>

<p><b>Parameters</b></p>
<p><i>buffer</i> Pointer to a byte array where the content is stored
<br/>
<i>buflen</i> Length of the data in the buffer in bytes</p>
<p><b>Returns</b></p>
<p>Number of bytes written into the large object</p>
<p><b>Exceptions</b></p>
<p><i></i><b>OpenDBX::Exception</b><i></i><b> If the underlying database library returns an error</b></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for opendbx from the source code.</p>
