---
title: "bobcat(7)"
name: "bobcat"
section: "7"
letter: "b"
url: "/docs/linux/man/7-bobcat/"
description: "Bobcat – Overview of classes in the Bobcat library"
---

<p>Bobcat – Overview of classes in the Bobcat library</p> <h2>DESCRIPTION</h2>
<p>The classes of the <b>Bobcat</b> library may be used after including <i>bobcat/classname</i> in sources.</p>
<p>Generally, programs using the <b>Bobcat</b> library must be at least linked against the <b>Bobcat</b> library. Refer to section <b>LINKING</b> for more informatin about linking programs to required libraries.</p>
<p>All classes and other elements are defined in the <i>FBB</i> namespace. For some classes <i>manipulators</i> are available, which are defined in the <i>FBB</i> namespace. An overview of all manipulators defined in the <i>FBB</i> namespace is provided by <i>man -e bobcat manipulators</i>.</p>
<p>Beyond this section the section <b>CATEGORIES</b> groups classes that somehow belong together in various categories.</p>
<p>The following classes and functions are available:</p>
<p><b>FBB::Align</b>: Specifies <i>Table(Buf)</i> column and element alignments. <br/> (Manpage: <i>man -e bobcat align</i>)</p>
<p><b>FBB::Arg</b>: Interfaces the command line arguments, allowing for short- and long options. The class is implemented as a <i>Singleton</i>. <br/> (Manpage: <i>man -e bobcat arg</i>)</p>
<p><b>FBB::ArgConfig</b>: Inherits from <i>Arg</i> and <i>ConfigFile</i> allowing for options to be specified as command line options and/or configuration file options. The class is implemented as a <i>Singleton</i>. <br/> (Manpage: <i>man -e bobcat argconfig</i>)</p>
<p><b>FBB::A2x</b>: Ascii-to-x conversions of any type supporting extractions from <i>i[string]stream</i> objects. (Manpage: <i>man -e bobcat a2x</i>)</p>
<p><b>FBB::BigInt</b>: Wrapper class around the openssl BN_ functions for unlimited integer precision arithmetic. <br/> (Manpage: <i>man -e bobcat bigint</i>)</p>
<p><b>FBB::binary_search</b>: A modification of the STL <i>binary_search</i> algorithm returning the location of the searched value in a sorted series of values. <br/> (Manpage: <i>man -e bobcat binarysearch</i>)</p>
<p><b>FBB::BinOps</b>: A series of function templates implementing binary operators for classes that implement the matching binary assignment operators themselves. <br/> (Manpage: <i>man -e bobcat binops</i>)</p>
<p><b>FBB::BinOpsBase</b>: A class template implementing binary operators and compound assignment operators for classes that themselves implement swap members and members implementing the basic binary operation on objects of their class types themselves. <br/> (Manpage: <i>man -e bobcat binopsbase</i>)</p>
<p><b>FBB::CerrExtractor</b>: Executes child processes not expecting input but maybe writing its standard error stream. <br/> (Manpage: <i>man -e bobcat cerrextractor</i>)</p>
<p><b>FBB::CGI</b>: a class implementing the facilities accessing the data made available through the Common Gateway Interface. <br/> (Manpage: <i>man -e bobcat cgi</i>)</p>
<p><b>FBB::Cidr</b>: a class testing whether IP4 Internet addresses belong to address ranges defined by Classless Inter-Domain Routing (CIDR) address block specifications. <br/> (Manpage: <i>man -e bobcat cidr</i>)</p>
<p><b>FBB::CinInserter</b>: Executes child processes expecting input but not producing standard output. <br/> (Manpage: <i>man -e bobcat cininserter</i>)</p>
<p><b>FBB::ClientSocket</b>: a socket for tcp-communication with a server. <br/> (Manpage: <i>man -e bobcat clientsocket</i>)</p>
<p><b>FBB::CmdFinder</b>: Command-function associations. <br/> (Manpage: <i>man -e bobcat cmdfinder</i>)</p>
<p><b>FBB::CmdFinderBase</b>: Base class for <i>CmdFinder</i>. <br/> (Manpage: <i>man -e bobcat cmdfinderbase</i>)</p>
<p><b>FBB::Config</b>: Processing standard configuration files. <br/> (Manpage: <i>man -e bobcat config</i>)</p>
<p><b>FBB::ConfigFile</b>: Processing standard configuration files (deprecated, use <b>Config</b>). <br/> (Manpage: <i>man -e bobcat configfile</i>)</p>
<p><b>FBB::CoutExtractor</b>: Executes child processes not expecting input but maybe producing standard output. <br/> (Manpage: <i>man -e bobcat coutextractor</i>)</p>
<p><b>FBB::CSVTable</b>: Construct tables row-by-row. <br/> (Manpage: <i>man -e bobcat csvtable</i>)</p>
<p><b>FBB::CSV4180</b>: Objects of this class allow for easy handling of comma-separated values (implements RFC 4180). <br/> (Manpage: <i>man -e bobcat csv4180</i>)</p>
<p><b>FBB::DateTime</b>: Manipulations with date and time values. <br/> (Manpage: <i>man -e bobcat datetime</i>)</p>
<p><b>FBB::DiffieHellman</b>: Computing shared keys using the Diffie-Hellman algorithm. <br/> (Manpage: <i>man -e bobcat diffiehellman</i>)</p>
<p><b>FBB::DigestBuf</b>: Computing message digests. <br/> (Manpage: <i>man -e bobcat digestbuf</i>)</p>
<p><b>FBB::ECDH</b>: Computing shared keys using the elliptic curve based Diffie-Hellman algorithm. <br/> (Manpage: <i>man -e bobcat ecdh</i>)</p>
<p><b>FBB::Eoi</b>: <i>std::streambuf</i> offering the <i>eoi</i> manipulator. <br/> (Manpage: <i>man -e bobcat eoi</i>)</p>
<p><b>FBB::Eoi</b>: <i>std::streambuf</i> offering the <i>eoi</i> manipulator. <br/> (Manpage: <i>man -e bobcat eoi</i>)</p>
<p><b>FBB::EoiBuf</b>: <i>std::streambuf</i> offering the <i>eoi</i> manipulator and a configurable stream buffer. <br/> (Manpage: <i>man -e bobcat eoibuf</i>)</p>
<p><b>FBB::Exception</b>: objects of this class accept <i>ostream</i> insertions, and are also <i>std::exception</i> objects. <br/> (Manpage: <i>man -e bobcat exception</i>)</p>
<p><b>FBB::Exec</b>: Executes child processes not expecting input and not producing standard output. <br/> (Manpage: <i>man -e bobcat exec</i>)</p>
<p><b>FBB::Field</b>: class template retrieving and modifying position based fields in numbers using configurable number systems. <br/> (Manpage: <i>man -e bobcat field</i>)</p>
<p><b>FBB::Flock</b>: (Un)Locks access to a file allowing multiple programs to synchronize the use of the same data. <br/> (Manpage: <i>man -e bobcat flock</i>)</p>
<p><b>FBB::Fork</b>: Defines <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) as part of a Template Algorithm Design Pattern. <br/> (Manpage: <i>man -e bobcat fork</i>)</p>
<p><b>FBB::GetHostent</b>: Obtains <i>hostent</i> struct from hostname or -address. <br/> (Manpage: <i>man -e bobcat gethostent</i>)</p>
<p><b>FBB::Glob</b>: Obtain a list of files matching a certain pattern. <br/> (Manpage: <i>man -e bobcat glob</i>)</p>
<p><b>FBB::HmacBuf</b>: Computing HMAC message digests. <br/> (Manpage: <i>man -e bobcat hmacbuf</i>)</p>
<p><b>FBB::Hostname</b>: Derived from <i>Hostent</i>, allows the initialization from a <i>std::string</i>, or from an <i>FBB::InetAddrress</i>. <br/> (Manpage: <i>man -e bobcat hostname</i>)</p>
<p><b>FBB::IBase64Stream</b>: stream implementing base64 encoding and decoding, using a <i>FBB::Base64Streambuf</i> stream buffer. <br/> (Manpage: <i>man -e bobcat ibase64stream</i>)</p>
<p><b>FBB::IBase64Buf</b>: <i>FBB::IFilterBuf</i> specialization implementing base64 encoding and decoding. <br/> (Manpage: <i>man -e bobcat ibase64buf</i>)</p>
<p><b>FBB::IFdStream/FBB::IFdStreamS</b>: stream extracting information from a device whose file descriptor is available. <br/> (Manpage: <i>man -e bobcat ifdstream</i>)</p>
<p><b>FBB::IFdBuf/FBB::IFdBufS</b>: Input stream buffer initialized by a file descriptor. <br/> (Manpage: <i>man -e bobcat ifdbuf</i>)</p>
<p><b>FBB::IFilterBuf</b>: <i>std::streambuf</i> specialization implementing an <i>std::istream</i> filtering design pattern. <br/> (Manpage: <i>man -e bobcat ifilterbuf</i>)</p>
<p><b>FBB::ImmapStream</b>: stream extracting information from a file using <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) to load the file’s data into memory. <br/> (Manpage: <i>man -e bobcat immapstream</i>)</p>
<p><b>FBB::IOmmapStream</b>: stream extracting information from and/or writing information to a file using <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) to load the file’s data into memory. <br/> (Manpage: <i>man -e bobcat iommapstream</i>)</p>
<p><b>FBB::Indent</b>: Class and manipulators performing text indentation. <br/> (Manpage: <i>man -e bobcat indent</i>)</p>
<p><b>FBB::InetAddress</b>: Base class (no public constructor) for objects representing an internet address as used with sockets. Contains address and portnumbers. <br/> (Manpage: <i>man -e bobcat inetaddress</i>)</p>
<p><b>FBB::IOStream</b>: class combining <i>std::istream</i> and <i>std::ostream</i> features. <br/> (Manpage: <i>man -e bobcat iostream</i>)</p>
<p><b>FBB::IOBuf</b>: <i>std::streambuf</i> specialization allowing combined input and output operations. <br/> (Manpage: <i>man -e bobcat iobuf</i>)</p>
<p><b>FBB::IQuotedPrintableStream</b>: stream implementing quoted printable encoding and decoding, using a <i>FBB::IQuotedPrintableBuf</i> stream buffer. <br/> (Manpage: <i>man -e bobcat iquotedprintablestream</i>)</p>
<p><b>FBB::IQuotedPrintableBuf</b>: <i>FBB::IFilterBuf</i> specialization implementing quoted printable encoding and decoding. <br/> (Manpage: <i>man -e bobcat iquotedprintablebuf</i>)</p>
<p><b>FBB::IRandStream</b>: stream to extract random numbers from. <br/> (Manpage: <i>man -e bobcat irandstream</i>)</p>
<p><b>FBB::ISymCryptStream</b>: stream implementing symmetric encryption and decryption, using a <i>FBB::ISymCryptStreambuf</i> stream buffer. <br/> (Manpage: <i>man -e bobcat isymcryptstream</i>)</p>
<p><b>FBB::ISymCryptStreambuf</b>: <i>FBB::IFilterBuf</i> specialization implementing symmetric cryptography. <br/> (Manpage: <i>man -e bobcat isymcryptstreambuf</i>)</p>
<p><b>FBB::Iterator</b>: a class template creating a bidirectional iterator returning values of a specified type. <br/> (Manpage: <i>man -e bobcat iterator</i>)</p>
<p><b>FBB::Hash...</b>: Various class templates implementing mapping containers using hashing. <br/> (Manpage: <i>man -e bobcat hash</i>)</p>
<p><b>FBB::Hostent</b>: Wrapper around the <i>hostent</i> struct. <br/> (Manpage: <i>man -e bobcat hostent</i>)</p>
<p><b>FBB::LDC</b>: Large Digital Converter converts (large) values for various radices. <br/> (Manpage: <i>man -e bobcat ldc</i>)</p>
<p><b>FBB::level</b>: Manipulator setting the log-level of <i>FBB::Log</i> objects. <br/> (Manpage: <i>man -e bobcat level</i>)</p>
<p><b>FBB::LinearMap</b>: a class template container implementing a map using a linear search algorithm. <br/> (Manpage: <i>man -e bobcat linearmap</i>)</p>
<p><b>FBB::lm</b>: Manipulator setting the left margin of <i>FBB::OFoldStream</i> objects. <br/> (Manpage: <i>man -e bobcat lm</i>)</p>
<p><b>FBB::LocalClientSocket</b>: a Unix domain socket for tcp-communication with a Unix domain (local) server. <br/> (Manpage: <i>man -e bobcat localclientsocket</i>)</p>
<p><b>FBB::LocalServerSocket</b>: defines a Unix domain socket to which clients on the local host can connect. <br/> (Manpage: <i>man -e bobcat localserversocket</i>)</p>
<p><b>FBB::LocalSocketBase</b>: Base class for <i>LocalClientSocket</i> and <i>LocalServerSocket</i>. <br/> (Manpage: <i>man -e bobcat localsocketbase</i>)</p>
<p><b>FBB::Log</b>: <i>std::ostream</i> handling log messages. <br/> (Manpage: <i>man -e bobcat log</i>)</p>
<p><b>FBB::LogBuf</b>: <i>std::streambuf</i> handling log messages. <br/> (Manpage: <i>man -e bobcat logbuf</i>)</p>
<p><b>FBB::MailHeaders</b>: extracts mail headers from SMTP-email. <br/> (Manpage: <i>man -e bobcat mailheaders</i>)</p>
<p><b>FBB::Manipulators</b>: manipulators defined in the namespace <b>FBB</b>. <br/> (Manpage: <i>man -e bobcat manipulators</i>)</p>
<p><b>FBB::Mbuf</b>: <i>std::streambuf</i> specialization for inserting messages, mainly used by <i>FBB::Mstream</i> objects. <br/> (Manpage: <i>man -e bobcat mbuf</i>)</p>
<p><b>FBB::Milter</b>: interfaces the sendmail mail filter facilities. <br/> (Manpage: <i>man -e bobcat milter</i>)</p>
<p><b>FBB::mlm</b>: Manipulator modifying the left margin of <i>FBB::OFoldStream</i> objects. <br/> (Manpage: <i>man -e bobcat mlm</i>)</p>
<p><b>FBB::MmapBuf</b>: <i>std::streambuf</i> using <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) to load the file’s data into memory. <br/> (Manpage: <i>man -e bobcat mmapbuf</i>)</p>
<p><b>FBB::OmmapStream</b>: stream writing information to a file using <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) to load the file’s data into memory. <br/> (Manpage: <i>man -e bobcat ommapstream</i>)</p>
<p><b>FBB::Mstream</b>: Inserts messages into streams. <br/> (Manpage: <i>man -e bobcat mstream</i>)</p>
<p><b>FBB::MultiBuf</b>: <i>std::streambuf</i> specializations performing insertions to multiple <i>std::ostream</i> objects. <br/> (Manpage: <i>man -e bobcat multibuf</i>)</p>
<p><b>FBB::OFdStream</b>: stream inserting information into a device whose file descriptor is available. <br/> (Manpage: <i>man -e bobcat ofdstream</i>)</p>
<p><b>FBB::OFdBuf</b>: Output stream buffer initialized by a file descriptor. <br/> (Manpage: <i>man -e bobcat ofdbuf</i>)</p>
<p><b>FBB::OFilterBuf</b>: <i>std::streambuf</i> specialization implementing an <i>std::ostream</i> filtering design pattern. <br/> (Manpage: <i>man -e bobcat ofilterbuf</i>)</p>
<p><b>FBB::OFoldStream</b>: <i>std::ostream</i> using an <i>OFoldBuf</i> as its streambuf. <br/> (Manpage: <i>man -e bobcat ofoldstream</i>)</p>
<p><b>FBB::OFoldBuf</b>: <i>OFilterBuf</i> (<i>std::streambuf</i>) specialization folding text lines between left and right margins. <br/> (Manpage: <i>man -e bobcat ofoldbuf</i>)</p>
<p><b>FBB::OHexBuf</b>: <i>OHexBuf</i> (<i>std::streambuf</i>) specialization inserting characters into a stream by their hex values. <br/> (Manpage: <i>man -e bobcat ohexbuf</i>)</p>
<p><b>FBB::OmmapStream</b>: stream writing information to a file using <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) to load the file’s data into memory. <br/> (Manpage: <i>man -e bobcat ommapstream</i>)</p>
<p><b>FBB::OMutexStream</b>: Mutex protected <i>std::ostream</i>. <br/> (Manpage: <i>man -e bobcat mxstream</i>)</p>
<p><b>FBB::OneKey</b>: Single keystroke input, not requiring `Return’. <br/> (Manpage: <i>man -e bobcat onekey</i>)</p>
<p><b>FBB::OSymCryptStream</b>: stream implementing symmetric encryption and decryption, using a <i>FBB::OSymCryptStreambuf</i> stream buffer. <br/> (Manpage: <i>man -e bobcat osymcryptstream</i>)</p>
<p><b>FBB::OSymCryptStreambuf</b>: streambuf derived from <i>FBB::EoiBuf</i> implementing symmetric cryptography. <br/> (Manpage: <i>man -e bobcat osymcryptstreambuf</i>)</p>
<p><b>FBB::Pattern</b>: Regular expression pattern matching. <br/> (Manpage: <i>man -e bobcat pattern</i>)</p>
<p><b>FBB::Pipe</b>: Defines a system level pipe. <br/> (Manpage: <i>man -e bobcat pipe</i>)</p>
<p><b>FBB::PrimeFactors</b>: Prime-number factorization of (BigInt) values. <br/> (Manpage: <i>man -e bobcat primefactors</i>)</p>
<p><b>FBB::Process</b>: Runs child processes, defining pipes between parents and child processes. <br/> (Manpage: <i>man -e bobcat process</i>)</p>
<p><b>FBB::PtrIter</b>: Input iterator whose dereferenced value returns a pointer rather than a reference to an element. Also offers: a <i>ptrIter</i> function template. <br/> (Manpage: <i>man -e bobcat ptriter</i>)</p>
<p><b>FBB::RandBuf</b>: implements a <i>streambuf</i> generating random numbers. <br/> (Manpage: <i>man -e bobcat randbuf</i>)</p>
<p><b>FBB::RandomMt</b>: class template generating random numbers. <br/> (Manpage: <i>man -e bobcat randommt</i>)</p>
<p><b>FBB::Ranger</b>: a class template creating ranges that are accepted by range-based for-loops. Also offered: a <i>ranger</i> function template. <br/> (Manpage: <i>man -e bobcat ranger</i>)</p>
<p><b>FBB::ReadLineBuf</b>: implements a <i>streambuf</i> using the Gnu <i>readline</i> library to allow editing an <i>std::istream</i>’s content. <br/> (Manpage: <i>man -e bobcat readlinebuf</i>)</p>
<p><b>FBB::ReadLineHistory</b>: provides access to the history of lines read from a <i>ReadLineBuf</i>. <br/> (Manpage: <i>man -e bobcat readlinehistory</i>)</p>
<p><b>FBB::ReadLineStream</b>: <i>std::istream</i> class using a <i>ReadLineBuf</i> for its <i>std::streambuf</i>. <br/> (Manpage: <i>man -e bobcat readlinestream</i>)</p>
<p><b>FBB::Redirector</b>: Defines system level file redirection. <br/> (Manpage: <i>man -e bobcat redirector</i>)</p>
<p><b>FBB::repeat</b>: Two short extensions of the STL <i>for_each</i> generic algorithm. <br/> (Manpage: <i>man -e bobcat repeat</i>)</p>
<p><b>FBB::Reverse</b>: a class template creating a reverse iterator returning values of a specified type. <br/> (Manpage: <i>man -e bobcat reverse</i>)</p>
<p><b>FBB::Selector</b>: Offers timed delays and multiple file I/O. <br/> (Manpage: <i>man -e bobcat selector</i>)</p>
<p><b>FBB::Semaphore</b>: Dijkstra’s (1962) Semaphore data type. <br/> (Manpage: <i>man -e bobcat semaphore</i>)</p>
<p><b>FBB::ServerSocket</b>: defines a socket to which clients can connect. <br/> (Manpage: <i>man -e bobcat serversocket</i>)</p>
<p><b>FBB::Signal</b>: Defines signals, allowing signal handlers to use object’s data members c.q. to call object’s members functions. <br/> (Manpage: <i>man -e bobcat signal</i>)</p>
<p><b>FBB::SocketBase</b>: Base class for <i>ClientSocket</i> and <i>ServerSocket</i>. <br/> (Manpage: <i>man -e bobcat socketbase</i>)</p>
<p><b>FBB::Stat</b>: Determines file characteristics. <br/> (Manpage: <i>man -e bobcat stat</i>)</p>
<p><b>FBB::StdExtractor</b>: Executes child processes not expecting input but maybe writing their standard output and error streams. <br/> (Manpage: <i>man -e bobcat stdextractor</i>)</p>
<p><b>FBB::String</b>: Offers extended <i>std::string</i> functionality. <br/> (Manpage: <i>man -e bobcat string</i>)</p>
<p><b>FBB::StringLine</b>: Offers <i>operator&gt;&gt;</i> extracting lines from <i>std::istream</i> objects. <br/> (Manpage: <i>man -e bobcat stringline</i>)</p>
<p><b>FBB::SyslogBuf</b>: streambuf to Buffer generating <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3) messages. <br/> (Manpage: <i>man -e bobcat syslogbuf</i>)</p>
<p><b>FBB::SyslogStream</b>: stream to Output stream inserting <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3) messages. <br/> (Manpage: <i>man -e bobcat syslogstream</i>)</p>
<p><b>FBB::fswap</b>: templates implementing memory bytes based swap functionality <br/> (Manpage: <i>man -e bobcat fswap</i>)</p>
<p><b>FBB::Table</b>: Display tables row- or column-wise. <br/> (Manpage: <i>man -e bobcat table</i>)</p>
<p><b>FBB::TableBuf</b>: Display tables row- or column-wise. <br/> (Manpage: <i>man -e bobcat tablebuf</i>)</p>
<p><b>FBB::TableLines</b>: Support class for the class <i>Table(Buf)</i>. <br/> (Manpage: <i>man -e bobcat tablelines</i>)</p>
<p><b>FBB::TableSupport</b>: Support class for the class <i>Table(Buf)</i>. <br/> (Manpage: <i>man -e bobcat tablesupport</i>)</p>
<p><b>FBB::TempStream</b>: Temporary fstream. <br/> (Manpage: <i>man -e bobcat tempstream</i>)</p>
<p><b>FBB::Tty</b>: Controls echoing of characters entered at the terminal. <br/> (Manpage: <i>man -e bobcat tty</i>)</p>
<p><b>FBB::TypeTrait</b>: Traits class template to determine various characteristics of types. <br/> (Manpage: <i>man -e bobcat typetrait</i>)</p>
<p><b>FBB::User</b>: Determines the current user’s parameters from <i>/etc/passwd</i>. <br/> (Manpage: <i>man -e bobcat user</i>)</p>
<p><b>FBB::Xpointer</b>: sets and retrieves the X-windows pointer. <br/> (Manpage: <i>man -e bobcat xpointer</i>)</p>
<p><b>FBB::X2a</b>: x-to-Ascii conversions of any type supporting insertions into <i>o[string]stream</i> objects. <br/> (Manpage: <i>man -e bobcat x2a</i>)</p> <h2>CATEGORIES</h2>
<p>This section groups classes that somehow belong together. The following categories are offered:</p>
<dl> 
<dt>o</dt> 
<dd><b>COMMAND LINE INTERFACE AND CONFIGURATION FILES</b></dd> 
<dt>o</dt> 
<dd><b>CONVERSIONS</b></dd> 
<dt>o</dt> 
<dd><b>DATE AND TIME</b></dd> 
<dt>o</dt> 
<dd><b>ERRORS AND MESSAGE HANDLING</b></dd> 
<dt>o</dt> 
<dd><b>GENERIC ALGORITHM EXTENSIONS</b></dd> 
<dt>o</dt> 
<dd><b>INTERNET / NETWORKING</b></dd> 
<dt>o</dt> 
<dd><b>OPENSSL AND ENCRYPTION</b></dd> 
<dt>o</dt> 
<dd><b>PATTERN MATCHING</b></dd> 
<dt>o</dt> 
<dd><b>PROCESSES, SIGNALS, THREADS</b></dd> 
<dt>o</dt> 
<dd><b>STREAMS AND FILES</b></dd> 
<dt>o</dt> 
<dd><b>SHARED MEMORY</b></dd> 
<dt>o</dt> 
<dd><b>TABLES</b></dd> 
<dt>o</dt> 
<dd><b>VARIOUS TEMPLATES</b></dd> 
<dt>o</dt> 
<dd><b>VARIOUS OTHER CLASSES</b>  </dd> 
<dt>o</dt> 
<dd><b>COMMAND LINE INTERFACE AND CONFIGURATION FILES</b></dd> 
 
<dd><b>FBB::Arg</b>: Interfaces the command line arguments, allowing for short- and long options. The class is implemented as a <i>Singleton</i>. <br/> (Manpage: <i>man -e bobcat arg</i>)</dd> 
 
<dd><b>FBB::ArgConfig</b>: Inherits from <i>Arg</i> and <i>ConfigFile</i> allowing for options to be specified as command line options and/or configuration file options. The class is implemented as a <i>Singleton</i>. <br/> (Manpage: <i>man -e bobcat argconfig</i>)</dd> 
 
<dd><b>FBB::CmdFinder</b>: Command-function associations. <br/> (Manpage: <i>man -e bobcat cmdfinder</i>)</dd> 
 
<dd><b>FBB::CmdFinderBase</b>: Base class for <i>CmdFinder</i>. <br/> (Manpage: <i>man -e bobcat cmdfinderbase</i>)</dd> 
 
<dd><b>FBB::Config</b>: Processing standard configuration files. <br/> (Manpage: <i>man -e bobcat configfile</i>)</dd> 
 
<dd><b>FBB::ConfigFile</b>: Processing standard configuration files (deprecated, use <b>Config</b>). <br/> (Manpage: <i>man -e bobcat configfile</i>)</dd> 
<dt>o</dt> 
<dd><b>CONVERSIONS</b></dd> 
 
<dd><b>FBB::A2x</b>: Ascii-to-x conversions of any type supporting extractions from <i>i[string]stream</i> objects. (Manpage: <i>man -e bobcat a2x</i>)</dd> 
 
<dd><b>FBB::BigInt</b>: Wrapper class around the openssl BN_ functions for unlimited integer precision arithmetic. <br/> (Manpage: <i>man -e bobcat bigint</i>)</dd> 
 
<dd><b>FBB::CSV4180</b>: Objects of this class allow easy handling of comma-separated values (implements RFC 4180). <br/> (Manpage: <i>man -e bobcat csv</i>)</dd> 
 
<dd><b>FBB::IBase64Stream</b>: stream implementing base64 encoding and decoding, using a <i>FBB::Base64Streambuf</i> stream buffer. <br/> (Manpage: <i>man -e bobcat ibase64stream</i>)</dd> 
 
<dd><b>FBB::IBase64Buf</b>: <i>FBB::IFilterBuf</i> specialization implementing base64 encoding and decoding. <br/> (Manpage: <i>man -e bobcat ibase64buf</i>)</dd> 
 
<dd><b>FBB::IQuotedPrintableStream</b>: stream implementing quoted printable encoding and decoding, using a <i>FBB::IQuotedPrintableBuf</i> stream buffer. <br/> (Manpage: <i>man -e bobcat iquotedprintablestream</i>)</dd> 
 
<dd><b>FBB::IQuotedPrintableBuf</b>: <i>FBB::IFilterBuf</i> specialization implementing quoted printable encoding and decoding. <br/> (Manpage: <i>man -e bobcat iquotedprintablebuf</i>)</dd> 
 
<dd><b>FBB::LDC</b>: Large Digital Converter converts (large) values for various radices. <br/> (Manpage: <i>man -e bobcat ldc</i>)</dd> 
 
<dd><b>FBB::X2a</b>: x-to-Ascii conversions of any type supporting insertions into <i>o[string]stream</i> objects. <br/> (Manpage: <i>man -e bobcat x2a</i>)</dd> 
<dt>o</dt> 
<dd><b>DATE AND TIME</b></dd> 
 
<dd><b>FBB::DateTime</b>: Manipulations with date and time values. <br/> (Manpage: <i>man -e bobcat datetime</i>)</dd> 
<dt>o</dt> 
<dd><b>ERRORS AND MESSAGE HANDLING</b></dd> 
 
<dd><b>FBB::Exception</b>: objects of this class accept <i>ostream</i> insertions, and are also <i>std::exception</i> objects. <br/> (Manpage: <i>man -e bobcat exception</i>)</dd> 
 
<dd><b>FBB::level</b>: Manipulator setting the log-level of <i>FBB::Log</i> objects. <br/> (Manpage: <i>man -e bobcat level</i>)</dd> 
 
<dd><b>FBB::Log</b>: <i>std::ostream</i> handling log messages. <br/> (Manpage: <i>man -e bobcat log</i>)</dd> 
 
<dd><b>FBB::LogBuf</b>: <i>std::streambuf</i> handling log messages. <br/> (Manpage: <i>man -e bobcat logbuf</i>)</dd> 
 
<dd><b>FBB::SyslogBuf</b>: streambuf to Buffer generating <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3) messages. <br/> (Manpage: <i>man -e bobcat syslogbuf</i>)</dd> 
 
<dd><b>FBB::SyslogStream</b>: stream to Output stream inserting <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3) messages. <br/> (Manpage: <i>man -e bobcat syslogstream</i>)</dd> 
<dt>o</dt> 
<dd><b>GENERIC ALGORITHM EXTENSIONS</b></dd> 
 
<dd><b>FBB::binary_search</b>: A modification of the STL <i>binary_search</i> algorithm returning the location of the searched value in a sorted series of values. <br/> (Manpage: <i>man -e bobcat binarysearch</i>)</dd> 
 
<dd><b>FBB::LinearMap</b>: a class template container implementing a map using a linear search algorithm. <br/> (Manpage: <i>man -e bobcat linearmap</i>)</dd> 
 
<dd><b>FBB::repeat</b>: Two short extensions of the STL <i>for_each</i> generic algorithm. <br/> (Manpage: <i>man -e bobcat repeat</i>)</dd> 
<dt>o</dt> 
<dd><b>INTERNET / NETWORKING</b></dd> 
 
<dd><b>FBB::CGI</b>: a class implementing the facilities accessing the data made available through the Common Gateway Interface. <br/> (Manpage: <i>man -e bobcat cgi</i>)</dd> 
 
<dd><b>FBB::Cidr</b>: a class testing whether IP4 Internet addresses belong to address ranges defined by Classless Inter-Domain Routing (CIDR) address block specifications. <br/> (Manpage: <i>man -e bobcat cidr</i>)</dd> 
 
<dd><b>FBB::ClientSocket</b>: a socket for tcp-communication with a server. <br/> (Manpage: <i>man -e bobcat clientsocket</i>)</dd> 
 
<dd><b>FBB::GetHostent</b>: Obtains <i>hostent</i> struct from hostname or -address. <br/> (Manpage: <i>man -e bobcat gethostent</i>)</dd> 
 
<dd><b>FBB::Hostname</b>: Derived from <i>Hostent</i>, allows the initialization from a <i>std::string</i>, or from an <i>FBB::InetAddrress</i>. <br/> (Manpage: <i>man -e bobcat hostname</i>)</dd> 
 
<dd><b>FBB::InetAddress</b>: Base class (no public constructor) for objects representing an internet address as used with sockets. Contains address and portnumbers. <br/> (Manpage: <i>man -e bobcat inetaddress</i>)</dd> 
 
<dd><b>FBB::Hostent</b>: Wrapper around the <i>hostent</i> struct. <br/> (Manpage: <i>man -e bobcat hostent</i>)</dd> 
 
<dd><b>FBB::LocalClientSocket</b>: a Unix domain socket for tcp-communication with a Unix domain (local) server. <br/> (Manpage: <i>man -e bobcat localclientsocket</i>)</dd> 
 
<dd><b>FBB::LocalServerSocket</b>: defines a Unix domain socket to which clients on the local host can connect. <br/> (Manpage: <i>man -e bobcat localserversocket</i>)</dd> 
 
<dd><b>FBB::LocalSocketBase</b>: Base class for <i>LocalClientSocket</i> and <i>LocalServerSocket</i>. <br/> (Manpage: <i>man -e bobcat localsocketbase</i>)</dd> 
 
<dd><b>FBB::MailHeaders</b>: extracts mail headers from SMTP-email. <br/> (Manpage: <i>man -e bobcat mailheaders</i>)</dd> 
 
<dd><b>FBB::Milter</b>: interfaces the sendmail mail filter facilities. <br/> (Manpage: <i>man -e bobcat milter</i>)</dd> 
 
<dd><b>FBB::ServerSocket</b>: defines a socket to which clients can connect. <br/> (Manpage: <i>man -e bobcat serversocket</i>)</dd> 
 
<dd><b>FBB::SocketBase</b>: Base class for <i>ClientSocket</i> and <i>ServerSocket</i>. <br/> (Manpage: <i>man -e bobcat socketbase</i>)</dd> 
<dt>o</dt> 
<dd><b>OPENSSL AND ENCRYPTION</b></dd> 
 
<dd><b>FBB::BigInt</b>: Wrapper class around the openssl BN_ functions for unlimited integer precision arithmetic. <br/> (Manpage: <i>man -e bobcat bigint</i>)</dd> 
 
<dd><b>FBB::DiffieHellman</b>: Computing shared keys using the Diffie-Hellman algorithm. <br/> (Manpage: <i>man -e bobcat diffiehellman</i>)</dd> 
 
<dd><b>FBB::DigestBuf</b>: Computing message digests. <br/> (Manpage: <i>man -e bobcat digestbuf</i>)</dd> 
 
<dd><b>FBB::ECDH</b>: Computing shared keys using the elliptic curve based Diffie-Hellman algorithm. <br/> (Manpage: <i>man -e bobcat ecdh</i>)</dd> 
 
<dd><b>FBB::HmacBuf</b>: Computing HMAC message digests. <br/> (Manpage: <i>man -e bobcat hmacbuf</i>)</dd> 
 
<dd><b>FBB::ISymCryptStream</b>: stream implementing symmetric encryption and decryption, using a <i>FBB::ISymCryptStreambuf</i> stream buffer. <br/> (Manpage: <i>man -e bobcat isymcryptstream</i>)</dd> 
 
<dd><b>FBB::ISymCryptStreambuf</b>: <i>FBB::IFilterBuf</i> specialization implementing symmetric cryptography. <br/> (Manpage: <i>man -e bobcat isymcryptstreambuf</i>)</dd> 
 
<dd><b>FBB::OSymCryptStream</b>: stream implementing symmetric encryption and decryption, using a <i>FBB::OSymCryptStreambuf</i> stream buffer. <br/> (Manpage: <i>man -e bobcat osymcryptstream</i>)</dd> 
 
<dd><b>FBB::OSymCryptStreambuf</b>: streambuf derived from <i>FBB::EoiBuf</i> implementing symmetric cryptography. <br/> (Manpage: <i>man -e bobcat osymcryptstreambuf</i>)</dd> 
<dt>o</dt> 
<dd><b>PATTERN MATCHING</b></dd> 
 
<dd><b>FBB::Glob</b>: Obtain a list of files matching a certain pattern. <br/> (Manpage: <i>man -e bobcat glob</i>)</dd> 
 
<dd><b>FBB::Pattern</b>: Regular expression pattern matching. <br/> (Manpage: <i>man -e bobcat pattern</i>)</dd> 
<dt>o</dt> 
<dd><b>PROCESSES, SIGNALS, THREADS</b></dd> 
 
<dd><b>FBB::Exec</b>: Executes child processes not expecting input and not producing standard output. <br/> (Manpage: <i>man -e bobcat exec</i>)</dd> 
 
<dd><b>FBB::CerrExtractor</b>: Executes child processes not expecting input but maybe writing its standard error stream. <br/> (Manpage: <i>man -e bobcat cerrextractor</i>)</dd> 
 
<dd><b>FBB::CoutExtractor</b>: Executes child processes not expecting input but maybe producing standard output. <br/> (Manpage: <i>man -e bobcat coutextractor</i>)</dd> 
 
<dd><b>FBB::Fork</b>: Defines <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) as part of a Template Algorithm Design Pattern. <br/> (Manpage: <i>man -e bobcat fork</i>)</dd> 
 
<dd><b>FBB::CinInserter</b>: Executes child processes expecting input but not producing standard output. <br/> (Manpage: <i>man -e bobcat cininserter</i>)</dd> 
 
<dd><b>FBB::Process</b>: Runs child processes, defining pipes between parents and child processes. <br/> (Manpage: <i>man -e bobcat process</i>)</dd> 
 
<dd><b>FBB::Semaphore</b>: Dijkstra’s (1962) Semaphore data type. <br/> (Manpage: <i>man -e bobcat semaphore</i>)</dd> 
 
<dd><b>FBB::Signal</b>: Defines signals, allowing signal handlers to use object’s data members c.q. to call object’s members functions. <br/> (Manpage: <i>man -e bobcat signal</i>)</dd> 
 
<dd><b>FBB::StdExtractor</b>: Executes child processes not expecting input but maybe writing their standard output and error streams. <br/> (Manpage: <i>man -e bobcat stdextractor</i>)</dd> 
<dt>o</dt> 
<dd><b>STREAMS AND FILES</b></dd> 
 
<dd><b>FBB::DigestBuf</b>: Computing message digests. <br/> (Manpage: <i>man -e bobcat digestbuf</i>)</dd> 
 
<dd><b>FBB::Eoi</b>: <i>std::streambuf</i> offering the <i>eoi</i> manipulator. <br/> (Manpage: <i>man -e bobcat eoi</i>)</dd> 
 
<dd><b>FBB::EoiBuf</b>: <i>std::streambuf</i> offering the <i>eoi</i> manipulator and a configurable stream buffer. <br/> (Manpage: <i>man -e bobcat eoibuf</i>)</dd> 
 
<dd><b>FBB::Flock</b>: (Un)Locks access to a file allowing multiple programs to synchronize the use of the same data. <br/> (Manpage: <i>man -e bobcat flock</i>)</dd> 
 
<dd><b>FBB::IFdStream/FBB::IFdStreamS</b>: stream extracting information from a device whose file descriptor is available. <br/> (Manpage: <i>man -e bobcat ifdstream</i>)</dd> 
 
<dd><b>FBB::IFdBuf/FBB::IFdBufS</b>: Input stream buffer initialized by a file descriptor. <br/> (Manpage: <i>man -e bobcat ifdbuf</i>)</dd> 
 
<dd><b>FBB::IFilterBuf</b>: <i>std::streambuf</i> specialization implementing an <i>std::istream</i> filtering design pattern. <br/> (Manpage: <i>man -e bobcat ifilterbuf</i>)</dd> 
 
<dd><b>FBB::ImmapStream</b>: stream extracting information from a file using <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) to load the file’s data into memory. <br/> (Manpage: <i>man -e bobcat immapstream</i>)</dd> 
 
<dd><b>FBB::IOmmapStream</b>: stream extracting information from and/or writing information to a file using <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) to load the file’s data into memory. <br/> (Manpage: <i>man -e bobcat iommapstream</i>)</dd> 
 
<dd><b>FBB::IOStream</b>: class combining <i>std::istream</i> and <i>std::ostream</i> features. <br/> (Manpage: <i>man -e bobcat iostream</i>)</dd> 
 
<dd><b>FBB::IOBuf</b>: <i>std::streambuf</i> specialization allowing combined input and output operations. <br/> (Manpage: <i>man -e bobcat iobuf</i>)</dd> 
 
<dd><b>FBB::IRandStream</b>: stream to extract random numbers from. <br/> ((Manpage: <i>man -e bobcat irandstream</i>))</dd> 
 
<dd><b>FBB::lm</b>: Manipulator setting the left margin of <i>FBB::OFoldStream</i> objects. <br/> (Manpage: <i>man -e bobcat lm</i>)</dd> 
 
<dd><b>FBB::Mbuf</b>: <i>std::streambuf</i> specialization for inserting messages, mainly used by <i>FBB::Mstream</i> objects. <br/> (Manpage: <i>man -e bobcat mbuf</i>)</dd> 
 
<dd><b>FBB::MemoryAccess</b>: Accesses shared memory data blocks. <br/> (Manpage: <i>man -e bobcat memoryaccess</i>)</dd> 
 
<dd><b>FBB::MemoryBridge</b>: Pimpl/bridge Interface to shared memory data. <br/> (Manpage: <i>man -e bobcat memorybridge</i>)</dd> 
 
<dd><b>FBB::MemoryBuf</b>: A <i>std::streambuf</i> specialization accessing <b>bobcat</b>’s shared memory data. <br/> (Manpage: <i>man -e bobcat memorybuf</i>)</dd> 
 
<dd><b>FBB::MemoryReadme</b>: Overview of <b>bobcat</b>’s shared memory classes. <br/> (Manpage: <i>man -e bobcat memoryreadme</i>)</dd> 
 
<dd><b>FBB::MemoryStream</b>: A <i>std::ifstream</i> specialization accessing <b>bobcat</b>’s shared memory data. <br/> . <br/> (Manpage: <i>man -e bobcat memorystream</i>)</dd> 
 
<dd><b>FBB::mlm</b>: Manipulator modifying the left margin of <i>FBB::OFoldStream</i> objects. <br/> (Manpage: <i>man -e bobcat mlm</i>)</dd> 
 
<dd><b>FBB::MmapBuf</b>: <i>std::streambuf</i> using <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) to load the file’s data into memory. <br/> (Manpage: <i>man -e bobcat mmapbuf</i>)</dd> 
 
<dd><b>FBB::Mstream</b>: Inserts messages into streams. <br/> (Manpage: <i>man -e bobcat mstream</i>)</dd> 
 
<dd><b>FBB::MultiBuf</b>: <i>std::streambuf</i> specializations performing insertions to multiple <i>std::ostream</i> objects. <br/> (Manpage: <i>man -e bobcat multibuf</i>)</dd> 
 
<dd><b>FBB::OFdStream</b>: stream inserting information into a device whose file descriptor is available. <br/> (Manpage: <i>man -e bobcat ofdstream</i>)</dd> 
 
<dd><b>FBB::OFdBuf</b>: Output stream buffer initialized by a file descriptor. <br/> (Manpage: <i>man -e bobcat ofdbuf</i>)</dd> 
 
<dd><b>FBB::OFilterBuf</b>: <i>std::streambuf</i> specialization implementing an <i>std::ostream</i> filtering design pattern. <br/> (Manpage: <i>man -e bobcat ofilterbuf</i>)</dd> 
 
<dd><b>FBB::OFoldStream</b>: <i>std::ostream</i> using an <i>OFoldBuf</i> as its streambuf. <br/> (Manpage: <i>man -e bobcat ofoldstream</i>)</dd> 
 
<dd><b>FBB::OFoldBuf</b>: <i>OFilterBuf</i> (<i>std::streambuf</i>) specialization folding text lines between left and right margins. <br/> (Manpage: <i>man -e bobcat ofoldbuf</i>)</dd> 
 
<dd><b>FBB::OHexBuf</b>: <i>OHexBuf</i> (<i>std::streambuf</i>) specialization inserting characters into a stream by their hex values. <br/> (Manpage: <i>man -e bobcat ohexbuf</i>)</dd> 
 
<dd><b>FBB::OmmapStream</b>: stream writing information to a file using <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) to load the file’s data into memory.  </dd> 
 
<dd><b>FBB::OMutexStream</b>: Mutex protected <i>std::ostream</i>. <br/> (Manpage: <i>man -e bobcat mxstream</i>)</dd> 
 
<dd><b>FBB::Pipe</b>: Defines a system level pipe. <br/> (Manpage: <i>man -e bobcat pipe</i>)</dd> 
 
<dd><b>FBB::RandBuf</b>: implements a <i>streambuf</i> generating random numbers. <br/> (Manpage: <i>man -e bobcat randbuf</i>)</dd> 
 
<dd><b>FBB::RandomMt</b>: class template generating random numbers. <br/> (Manpage: <i>man -e bobcat randommt</i>)</dd> 
 
<dd><b>FBB::ReadLineBuf</b>: implements a <i>streambuf</i> using the Gnu <i>readline</i> library to allow editing an <i>std::istream</i>’s content. <br/> (Manpage: <i>man -e bobcat readlinebuf</i>)</dd> 
 
<dd><b>FBB::ReadLineHistory</b>: provides access to the history of lines read from a <i>ReadLineBuf</i>. <br/> (Manpage: <i>man -e bobcat readlinehistory</i>)</dd> 
 
<dd><b>FBB::ReadLineStream</b>: <i>std::istream</i> class using a <i>ReadLineBuf</i> for its <i>std::streambuf</i>. <br/> (Manpage: <i>man -e bobcat readlinestream</i>)</dd> 
 
<dd><b>FBB::Redirector</b>: Defines system level file redirection. <br/> (Manpage: <i>man -e bobcat redirector</i>)</dd> 
 
<dd><b>FBB::Selector</b>: Offers timed delays and multiple file I/O. <br/> (Manpage: <i>man -e bobcat selector</i>)</dd> 
 
<dd><b>FBB::Stat</b>: Determines file characteristics. <br/> (Manpage: <i>man -e bobcat stat</i>)</dd> 
 
<dd><b>FBB::TempStream</b>: Temporary fstream. <br/> (Manpage: <i>man -e bobcat tempstream</i>)</dd> 
<dt>o</dt> 
<dd><b>SHARED MEMORY</b></dd> 
 
<dd><b>FBB::MemoryAccess</b>: Accesses shared memory data blocks. <br/> (Manpage: <i>man -e bobcat memoryaccess</i>)</dd> 
 
<dd><b>FBB::MemoryBridge</b>: Pimpl/bridge Interface to shared memory data. <br/> (Manpage: <i>man -e bobcat memorybridge</i>)</dd> 
 
<dd><b>FBB::MemoryBuf</b>: A <i>std::streambuf</i> specialization accessing <b>bobcat</b>’s shared memory data. <br/> (Manpage: <i>man -e bobcat memorybuf</i>)</dd> 
 
<dd><b>FBB::MemoryReadme</b>: Overview of <b>bobcat</b>’s shared memory classes. <br/> (Manpage: <i>man -e bobcat memoryreadme</i>)</dd> 
 
<dd><b>FBB::MemoryStream</b>: A <i>std::ifstream</i> specialization accessing <b>bobcat</b>’s shared memory data. <br/> . <br/> (Manpage: <i>man -e bobcat memorystream</i>)</dd> 
<dt>o</dt> 
<dd><b>TABLES</b></dd> 
 
<dd><b>FBB::Align</b>: Specifies <i>Table(Buf)</i> column and element alignments. <br/> (Manpage: <i>man -e bobcat align</i>)</dd> 
 
<dd><b>FBB::CSVTable</b>: Construct tables row-by-row. <br/> (Manpage: <i>man -e bobcat csvtable</i>)</dd> 
 
<dd><b>FBB::Table</b>: Display tables row- or column-wise. <br/> (Manpage: <i>man -e bobcat table</i>)</dd> 
 
<dd><b>FBB::TableBuf</b>: Display tables row- or column-wise. <br/> (Manpage: <i>man -e bobcat tablebuf</i>)</dd> 
 
<dd><b>FBB::TableLines</b>: Support class for the class <i>Table(Buf)</i>. <br/> (Manpage: <i>man -e bobcat tablelines</i>)</dd> 
 
<dd><b>FBB::TableSupport</b>: Support class for the class <i>Table(Buf)</i>. <br/> (Manpage: <i>man -e bobcat tablesupport</i>)</dd> 
<dt>o</dt> 
<dd><b>VARIOUS TEMPLATES</b></dd> 
 
<dd><b>FBB::binary_search</b>: A modification of the STL <i>binary_search</i> algorithm returning the location of the searched value in a sorted series of values. <br/> (Manpage: <i>man -e bobcat binarysearch</i>)</dd> 
 
<dd><b>FBB::BinOps</b>: A series of function templates implementing binary operators for classes that implement the matching binary assignment operators themselves. <br/> (Manpage: <i>man -e bobcat binops</i>)</dd> 
 
<dd><b>FBB::BinOpsBase</b>: A class template implementing binary operators and compound assignment operators for classes that themselves implement swap members and members implementing the basic binary operation on objects of their class types themselves. <br/> (Manpage: <i>man -e bobcat binopsbase</i>)</dd> 
 
<dd><b>FBB::Field</b>: class template retrieving and modifying position based fields in numbers using configurable number systems. <br/> (Manpage: <i>man -e bobcat field</i>)</dd> 
 
<dd><b>FBB::fswap</b>: templates implementing memory bytes based swap functionality <br/> (Manpage: <i>man -e bobcat fswap</i>)</dd> 
 
<dd><b>FBB::Hash...</b>: Various class templates implementing mapping containers using hashing. <br/> (Manpage: <i>man -e bobcat hash</i>)</dd> 
 
<dd><b>FBB::Iterator</b>: a class template creating a bidirectional iterator returning values of a specified type. <br/> (Manpage: <i>man -e bobcat iterator</i>)</dd> 
 
<dd><b>FBB::LinearMap</b>: a class template container implementing a map using a linear search algorithm. <br/> (Manpage: <i>man -e bobcat linearmap</i>)</dd> 
 
<dd><b>FBB::PtrIter</b>: Input iterator whose dereferenced value returns a pointer rather than a reference to an element. Also offers: a <i>ptrIter</i> function template. <br/> (Manpage: <i>man -e bobcat ptriter</i>)</dd> 
 
<dd><b>FBB::Ranger</b>: a class template creating ranges that are accepted by range-based for-loops. Also offered: a <i>ranger</i> function template. <br/> (Manpage: <i>man -e bobcat ranger</i>)</dd> 
 
<dd><b>FBB::repeat</b>: Two short extensions of the STL <i>for_each</i> generic algorithm. <br/> (Manpage: <i>man -e bobcat repeat</i>)</dd> 
 
<dd><b>FBB::Reverse</b>: a class template creating a reverse iterator returning values of a specified type. <br/> (Manpage: <i>man -e bobcat reverse</i>)</dd> 
 
<dd><b>FBB::TypeTrait</b>: Traits class template to determine various characteristics of types. <br/> (Manpage: <i>man -e bobcat typetrait</i>)</dd> 
<dt>o</dt> 
<dd><b>VARIOUS OTHER CLASSES</b></dd> 
 
<dd><b>FBB::CSV</b>: Objects of this class allow easy handling of comma-separated values. <br/> (Manpage: <i>man -e bobcat csv</i>)</dd> 
 
<dd><b>FBB::Indent</b>: Class and manipulators performing text indentation. <br/> (Manpage: <i>man -e bobcat indent</i>)</dd> 
 
<dd><b>FBB::Manipulators</b>: manipulators defined in the namespace <b>FBB</b>. <br/> (Manpage: <i>man -e bobcat manipulators</i>)</dd> 
 
<dd><b>FBB::OneKey</b>: Single keystroke input, not requiring `Return’. <br/> (Manpage: <i>man -e bobcat onekey</i>)</dd> 
 
<dd><b>FBB::PrimeFactors</b>: Pprime-number factorization of (BigInt) values. <br/> (Manpage: <i>man -e bobcat primefactors</i>)</dd> 
 
<dd><b>FBB::String</b>: Offers extended <i>std::string</i> functionality. <br/> (Manpage: <i>man -e bobcat string</i>)</dd> 
 
<dd><b>FBB::StringLine</b>: Offers <i>operator&gt;&gt;</i> extracting lines from <i>std::istream</i> objects. <br/> (Manpage: <i>man -e bobcat stringline</i>)</dd> 
 
<dd><b>FBB::Tty</b>: Controls echoing of characters entered at the terminal. <br/> (Manpage: <i>man -e bobcat tty</i>)</dd> 
 
<dd><b>FBB::User</b>: Determines the current user’s parameters from <i>/etc/passwd</i>. <br/> (Manpage: <i>man -e bobcat user</i>)</dd> 
 
<dd><b>FBB::Xpointer</b>: sets and retrieves the X-windows pointer. <br/> (Manpage: <i>man -e bobcat xpointer</i>)</dd>
</dl> <h2>LINKING</h2>
<p>To link programs against the shared <b>Bobcat</b> library (e.g., <i>libbobcat6.so</i>) it is usually sufficient to merely specify <i>-lbobcat</i>. E.g.,</p>
<pre>    g++ --std=c++2a main.cc -lbobcat
        </pre>

<p>Note: libraries that are indirectly required are no longer automatically linked to your program. With some classes (e.g., <i>BigInt</i>) the <i>libcrypto</i> library must also be specified, and programs using such classes must be linked against <i>bobcat</i> and <i>crypto</i>:</p>
<pre>    g++ --std=c++2a main.cc -lbobcat -lcrypto
        </pre><p>Man-pages of classes requiring additional libraries mention these additional libraries in their <b>SYNOPSIS</b> sections.</p><p>When using <i>static</i> linking, the situation is slightly more problematic, and no general rule can be provided here. To create a statically linked program the flag <i>-static</i> must be provided, but in addition the <i>-pthread</i> flag must often be specified as well. If, when statically linking your program, undefined references to <i>pthread_...</i> identifiers are reported, then that is a sure sign that you need to provide the <i>-pthread</i> flag as well.</p>
<p>When using static linking additional libraries, not specified at the man-pages, may also be required. E.g., when using the <i>Xpointer</i> class and using static linking, the command becomes:</p>
<pre>    g++  main.cc -static -pthread -lbobcat -lX11 -lxcb  -lXdmcp -lXau
        </pre><p>When encountering undefined references when using static linking missing libraries may be suggested by the linker or by its error messages. Alternatively, the missing libraries may be found by searching the Internet.</p><h2>FILES</h2>
<dl> 
<dt>o</dt> 
<dd><b>/usr/include/bobcat/&lt;classname&gt;</b>:</dd> 
<dt>o</dt> 
<dd><b>/usr/lib/libbobcat.*</b>: <br/> (shared, static libraries)  </dd>
</dl> <h2>SEE ALSO</h2>
<p>The individual <b>bobcat/3&lt;class&gt;</b> header files, with man-pages accessible using <i>man -e bobcat class</i> (all lowercase names)</p> <h2>BUGS</h2>
<p>No Reported Bugs.</p> <h2>BOBCAT PROJECT FILES</h2>
<dl> 
<dt>o</dt> 
<dd><i>https://fbb-git.gitlab.io/bobcat/</i>: gitlab project page;  </dd>
</dl>
<p>Debian Bobcat project files:</p>
<dl> 
<dt>o</dt> 
<dd><i>libbobcat6</i>: debian package containing the shared library, changelog and copyright note;</dd> 
<dt>o</dt> 
<dd><i>libbobcat-dev</i>: debian package containing the static library, headers, manual pages, and developer info;  </dd>
</dl> <h2>BOBCAT</h2>
<p>Bobcat is an acronym of `Brokken’s Own Base Classes And Templates’.</p> <h2>COPYRIGHT</h2>
<p>This is free software, distributed under the terms of the GNU General Public License (GPL).</p> <h2>AUTHOR</h2>
<p>Frank B. Brokken (<b>f.b.brokken@rug.nl</b>).</p>
