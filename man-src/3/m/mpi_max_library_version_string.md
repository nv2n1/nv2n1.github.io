---
title: "MPI_MAX_LIBRARY_VERSION_STRING(3)"
name: "mpi_max_library_version_string"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_max_library_version_string/"
description: "Constants – Meaning of MPI's defined constants"
---

<p>Constants – Meaning of MPI's defined constants</p> <h2>DATA TYPES</h2>
<p>Note that the Fortran types should only be used in Fortran programs, and the C types should only be used in C programs. For example, it is in error to use <i>MPI_INT</i> for a Fortran INTEGER. Datatypes are of type <i>MPI_Datatype</i> in C, type <i>INTEGER</i> in Fortran, and <i>Type(MPI_Datatype)</i> in Fortran08</p>
 <h2>C DATATYPES</h2>
<dl> 
<dt><b>MPI_CHAR</b></dt> 
<dd>- char</dd> 
<dt><b>MPI_SIGNED_CHAR</b></dt> 
<dd>- signed char</dd> 
<dt><b>MPI_UNSIGNED_CHAR</b></dt> 
<dd>- unsigned char</dd> 
<dt><b>MPI_BYTE</b></dt> 
<dd>- See standard; like unsigned char</dd> 
<dt><b>MPI_WCHAR</b></dt> 
<dd>- wide character (wchar_t)</dd> 
<dt><b>MPI_SHORT</b></dt> 
<dd>- short</dd> 
<dt><b>MPI_UNSIGNED_SHORT</b></dt> 
<dd>- unsigned short</dd> 
<dt><b>MPI_INT</b></dt> 
<dd>- int</dd> 
<dt><b>MPI_UNSIGNED</b></dt> 
<dd>- unsigned int</dd> 
<dt><b>MPI_LONG</b></dt> 
<dd>- long</dd> 
<dt><b>MPI_UNSIGNED_LONG</b></dt> 
<dd>- unsigned long</dd> 
<dt><b>MPI_LONG_LONG_INT</b></dt> 
<dd>- long long</dd> 
<dt><b>MPI_LONG_LONG</b></dt> 
<dd>- synonyn for <i>MPI_LONG_LONG_INT</i>  </dd> 
<dt><b>MPI_UNSIGNED_LONG_LONG</b></dt> 
<dd>- unsigned long long</dd> 
<dt><b>MPI_FLOAT</b></dt> 
<dd>- float</dd> 
<dt><b>MPI_DOUBLE</b></dt> 
<dd>- double</dd> 
<dt><b>MPI_LONG_DOUBLE</b></dt> 
<dd>- long double (some systems may not implement this)</dd> 
<dt><b>MPI_INT8_T</b></dt> 
<dd>- int8_t</dd> 
<dt><b>MPI_INT16_T</b></dt> 
<dd>- int16_t</dd> 
<dt><b>MPI_INT32_T</b></dt> 
<dd>- int32_t</dd> 
<dt><b>MPI_INT64_T</b></dt> 
<dd>- int64_t</dd> 
<dt><b>MPI_UINT8_T</b></dt> 
<dd>- uint8_t</dd> 
<dt><b>MPI_UINT16_T</b></dt> 
<dd>- uint16_t</dd> 
<dt><b>MPI_UINT32_T</b></dt> 
<dd>- uint32_t</dd> 
<dt><b>MPI_UINT64_T</b></dt> 
<dd>- uint64_t</dd> 
<dt><b>MPI_C_BOOL</b></dt> 
<dd>- _Bool</dd> 
<dt><b>MPI_C_FLOAT_COMPLEX</b></dt> 
<dd>- float _Complex</dd> 
<dt><b>MPI_C_COMPLEX</b></dt> 
<dd>- float _Complex</dd> 
<dt><b>MPI_C_DOUBLE_COMPLEX</b></dt> 
<dd>- double _Complex</dd> 
<dt><b>MPI_C_LONG_DOUBLE_COMPLEX</b></dt> 
<dd>- long double _Complex  <p>The following are datatypes for the MPI functions <i>MPI_MAXLOC</i> and <i>MPI_MINLOC</i> .</p>  </dd> 
<dt><b>MPI_FLOAT_INT</b></dt> 
<dd>- <i>struct { float, int }</i>  </dd> 
<dt><b>MPI_LONG_INT</b></dt> 
<dd>- <i>struct { long, int }</i>  </dd> 
<dt><b>MPI_DOUBLE_INT</b></dt> 
<dd>- <i>struct { double, int }</i>  </dd> 
<dt><b>MPI_SHORT_INT</b></dt> 
<dd>- <i>struct { short, int }</i>  </dd> 
<dt><b>MPI_2INT</b></dt> 
<dd>- <i>struct { int, int }</i>  </dd> 
<dt><b>MPI_LONG_DOUBLE_INT</b></dt> 
<dd>- <i>struct { long double, int }</i> ; this is an <b>optional</b> type, and may be set to <i>MPI_DATATYPE_NULL</i>   <p>Special datatypes for C and Fortran</p> </dd> 
<dt><b>MPI_PACKED</b></dt> 
<dd>- For <i>MPI_Pack</i> and <i>MPI_Unpack</i>  </dd> 
<dt><b>MPI_UB</b></dt> 
<dd>- For <i>MPI_Type_struct</i> ; an upper-bound indicator. Removed in MPI 3</dd> 
<dt><b>MPI_LB</b></dt> 
<dd>- For <i>MPI_Type_struct</i> ; a lower-bound indicator. Removed in MPI 3  </dd>
</dl> <h2>FORTRAN DATATYPES</h2>
<dl> 
<dt><b>MPI_REAL</b></dt> 
<dd>- <i>REAL</i>  </dd> 
<dt><b>MPI_INTEGER</b></dt> 
<dd>- <i>INTEGER</i>  </dd> 
<dt><b>MPI_LOGICAL</b></dt> 
<dd>- <i>LOGICAL</i>  </dd> 
<dt><b>MPI_DOUBLE_PRECISION</b></dt> 
<dd>- <i>DOUBLE PRECISION</i>  </dd> 
<dt><b>MPI_COMPLEX</b></dt> 
<dd>- <i>COMPLEX</i>  </dd> 
<dt><b>MPI_DOUBLE_COMPLEX</b></dt> 
<dd>- <i>complex*16</i> (or <i>complex*32</i> ) where supported. <p>The following datatypes are optional</p> </dd> 
<dt><b>MPI_INTEGER1</b></dt> 
<dd>- <i>integer*1</i> if supported</dd> 
<dt><b>MPI_INTEGER2</b></dt> 
<dd>- <i>integer*2</i> if supported</dd> 
<dt><b>MPI_INTEGER4</b></dt> 
<dd>- <i>integer*4</i> if supported</dd> 
<dt><b>MPI_INTEGER8</b></dt> 
<dd>- <i>integer*8</i> if supported</dd> 
<dt><b>MPI_INTEGER16</b></dt> 
<dd>- <i>integer*16</i> if supported</dd> 
<dt><b>MPI_REAL4</b></dt> 
<dd>- <i>real*4</i> if supported</dd> 
<dt><b>MPI_REAL8</b></dt> 
<dd>- <i>real*8</i> if supported</dd> 
<dt><b>MPI_REAL16</b></dt> 
<dd>- <i>real*16</i> if supported</dd> 
<dt><b>MPI_COMPLEX8</b></dt> 
<dd>- <i>complex*8</i> if supported</dd> 
<dt><b>MPI_COMPLEX16</b></dt> 
<dd>- <i>complex*16</i> if supported</dd> 
<dt><b>MPI_COMPLEX32</b></dt> 
<dd>- <i>complex*32</i> if supported <p>The following are datatypes for the MPI functions <i>MPI_MAXLOC</i> and <i>MPI_MINLOC</i> . In Fortran, these datatype always consist of two elements of the same Fortran type.</p> </dd> 
<dt><b>MPI_2INTEGER</b></dt> 
<dd>- <i>INTEGER,INTEGER</i>  </dd> 
<dt><b>MPI_2REAL</b></dt> 
<dd>- <i>REAL, REAL</i>  </dd> 
<dt><b>MPI_2DOUBLE_PRECISION</b></dt> 
<dd>- <i>DOUBLE PRECISION, DOUBLE PRECISION</i>  <p>MPI Datatypes for MPI Types</p> </dd> 
<dt><b>MPI_AINT</b></dt> 
<dd>- Datatype for an <i>MPI_Aint</i>  </dd> 
<dt><b>MPI_OFFSET</b></dt> 
<dd>- Datatype for an <i>MPI_Offset</i>  </dd> 
<dt><b>MPI_COUNT</b></dt> 
<dd>- Datatype for an <i>MPI_Count</i>   </dd>
</dl> <h2>MPI DATATYPE COMBINER NAMES</h2>
<dl> 
<dt><b>MPI_COMBINER_NAMED</b></dt> 
<dd>- a named predefined datatype</dd> 
<dt><b>MPI_COMBINER_DUP</b></dt> 
<dd>- MPI_TYPE_DUP</dd> 
<dt><b>MPI_COMBINER_CONTIGUOUS</b></dt> 
<dd>- MPI_TYPE_CONTIGUOUS</dd> 
<dt><b>MPI_COMBINER_VECTOR</b></dt> 
<dd>- MPI_TYPE_VECTOR</dd> 
<dt><b>MPI_COMBINER_HVECTOR_INTEGER</b></dt> 
<dd>- Removed in MPI-3</dd> 
<dt><b>MPI_COMBINER_HVECTOR</b></dt> 
<dd>- MPI_TYPE_CREATE_HVECTOR</dd> 
<dt><b>MPI_COMBINER_INDEXED</b></dt> 
<dd>- MPI_TYPE_INDEXED</dd> 
<dt><b>MPI_COMBINER_HINDEXED_INTEGER</b></dt> 
<dd>- Removed in MPI-3</dd> 
<dt><b>MPI_COMBINER_HINDEXED</b></dt> 
<dd>- MPI_TYPE_CREATE_HINDEXED</dd> 
<dt><b>MPI_COMBINER_INDEXED_BLOCK</b></dt> 
<dd>- MPI_TYPE_CREATE_INDEXED_BLOCK</dd> 
<dt><b>MPI_COMBINER_STRUCT_INTEGER</b></dt> 
<dd>- Removed in MPI-3</dd> 
<dt><b>MPI_COMBINER_STRUCT</b></dt> 
<dd>- MPI_TYPE_CREATE_STRUCT</dd> 
<dt><b>MPI_COMBINER_SUBARRAY</b></dt> 
<dd>- MPI_TYPE_CREATE_SUBARRAY</dd> 
<dt><b>MPI_COMBINER_DARRAY</b></dt> 
<dd>- MPI_TYPE_CREATE_DARRAY</dd> 
<dt><b>MPI_COMBINER_F90_REAL</b></dt> 
<dd>- MPI_TYPE_CREATE_F90_REAL</dd> 
<dt><b>MPI_COMBINER_F90_COMPLEX</b></dt> 
<dd>- MPI_TYPE_CREATE_F90_COMPLEX</dd> 
<dt><b>MPI_COMBINER_F90_INTEGER</b></dt> 
<dd>- MPI_TYPE_CREATE_F90_INTEGER</dd> 
<dt><b>MPI_COMBINER_RESIZED</b></dt> 
<dd>- MPI_TYPE_CREATE_RESIZED</dd> 
<dt><b>MPI_COMBINER_HINDEXED_BLOCK</b></dt> 
<dd>- MPI_TYPE_CREATE_HINDEXED_BLOCK  </dd>
</dl> <h2>MPI DATATYPE TYPE CLASSES</h2>
<p>MPI Type classes used with routines to return Fortran types with defined precision and range</p>
<dl> 
<dt><b>MPI_TYPECLASS_REAL</b></dt> 
<dd>- <i>REAL</i>  </dd> 
<dt><b>MPI_TYPECLASS_INTEGER</b></dt> 
<dd>- <i>INTEGER</i>  </dd> 
<dt><b>MPI_TYPECLASS_COMPLEX</b></dt> 
<dd>- <i>COMPLEX</i>   </dd>
</dl> <h2>MPI DARRAY AND SUBARRAY VALUES</h2>
<p>These values are used to create a datatype with the <i>DARRAY</i> and <i>SUBARRAY</i> constructors.</p>
<dl> 
<dt><b>MPI_ORDER_C</b></dt> 
<dd>- Row-major order (as used by C)</dd> 
<dt><b>MPI_ORDER_FORTRAN</b></dt> 
<dd>- Column-major order (as used by Fortran)</dd> 
<dt><b>MPI_DISTRIBUTE_BLOCK</b></dt> 
<dd>- Block distribution</dd> 
<dt><b>MPI_DISTRIBUTE_CYCLIC</b></dt> 
<dd>- Cyclic distribution</dd> 
<dt><b>MPI_DISTRIBUTE_NONE</b></dt> 
<dd>- This dimension is not distributed</dd> 
<dt><b>MPI_DISTRIBUTE_DFLT_DARG</b></dt> 
<dd>- Use the default distribution  </dd>
</dl> <h2>COMMUNICATORS</h2>
<p>Communicators are of type <i>MPI_Comm</i> in C, <i>INTEGER</i> in Fortran, and <i>Type(MPI_Comm)</i> in Fortran08</p>
<dl> 
<dt><b>MPI_COMM_WORLD</b></dt> 
<dd>- Contains all of the processes</dd> 
<dt><b>MPI_COMM_SELF</b></dt> 
<dd>- Contains only the calling process  </dd>
</dl> <h2>KIND OF COMMUNICATOR FOR 'MPI_COMM_SPLIT_TYPE'</h2>
<dl> 
<dt><b>MPI_COMM_TYPE_SHARED</b></dt> 
<dd>- All processes that can share memory are grouped into the same communicator.  </dd>
</dl> <h2>GROUPS</h2>
<p>Groups are of type <i>MPI_Group</i> in C, <i>INTEGER</i> in Fortran, and <i>Type(MPI_Group)</i> in Fortran08</p>

<dl> 
<dt><b>MPI_GROUP_EMPTY</b></dt> 
<dd>- A group containing no members.  </dd>
</dl> <h2>RESULTS OF THE COMPARE OPERATIONS ON GROUPS AND COMMUNICATORS</h2>
<dl> 
<dt><b>MPI_IDENT</b></dt> 
<dd>- Identical</dd> 
<dt><b>MPI_CONGRUENT</b></dt> 
<dd>- (only for <i>MPI_COMM_COMPARE</i> ) The groups are identical</dd> 
<dt><b>MPI_SIMILAR</b></dt> 
<dd>- Same members, but in a different order</dd> 
<dt><b>MPI_UNEQUAL</b></dt> 
<dd>- Different   </dd>
</dl> <h2>COLLECTIVE OPERATIONS</h2>
<p>The collective combination operations (e.g., <i>MPI_REDUCE</i> , <i>MPI_ALLREDUCE</i> , <i>MPI_REDUCE_SCATTER</i> , and <i>MPI_SCAN</i> ) take a combination operation. This operation is of type <i>MPI_Op</i> in C and of type <i>INTEGER</i> in Fortran. The predefined operations are</p>

<dl> 
<dt><b>MPI_MAX</b></dt> 
<dd>- return the maximum</dd> 
<dt><b>MPI_MIN</b></dt> 
<dd>- return the minimum</dd> 
<dt><b>MPI_SUM</b></dt> 
<dd>- return the sum</dd> 
<dt><b>MPI_PROD</b></dt> 
<dd>- return the product</dd> 
<dt><b>MPI_LAND</b></dt> 
<dd>- return the logical and</dd> 
<dt><b>MPI_BAND</b></dt> 
<dd>- return the bitwise and</dd> 
<dt><b>MPI_LOR</b></dt> 
<dd>- return the logical or</dd> 
<dt><b>MPI_BOR</b></dt> 
<dd>- return the bitwise of</dd> 
<dt><b>MPI_LXOR</b></dt> 
<dd>- return the logical exclusive or</dd> 
<dt><b>MPI_BXOR</b></dt> 
<dd>- return the bitwise exclusive or</dd> 
<dt><b>MPI_MINLOC</b></dt> 
<dd>- return the minimum and the location (actually, the value of the second element of the structure where the minimum of the first is found)</dd> 
<dt><b>MPI_MAXLOC</b></dt> 
<dd>- return the maximum and the location</dd> 
<dt><b>MPI_REPLACE</b></dt> 
<dd>- replace b with a</dd> 
<dt><b>MPI_NO_OP</b></dt> 
<dd>- perform no operation  </dd>
</dl> <h2>NOTES ON COLLECTIVE OPERATIONS</h2>
<p>The reduction functions ( <i>MPI_Op</i> ) do not return an error value. As a result, if the functions detect an error, all they can do is either call <i>MPI_Abort</i> or silently skip the problem. Thus, if you change the error handler from <i>MPI_ERRORS_ARE_FATAL</i> to something else, for example, <i>MPI_ERRORS_RETURN</i> , then no error may be indicated.</p>
<p>The reason for this is the performance problems in ensuring that all collective routines return the same error value.</p>
<p>Note that not all datatypes are valid for these functions. For example, <i>MPI_COMPLEX</i> is not valid for <i>MPI_MAX</i> and <i>MPI_MIN</i> . In addition, the MPI 1.1 standard did not include the C types <i>MPI_CHAR</i> and <i>MPI_UNSIGNED_CHAR</i> among the lists of arithmetic types for operations like <i>MPI_SUM</i> . However, since the C type <i>char</i> is an integer type (like <i>short</i> ), it should have been included. The MPI Forum will probably include <i>char</i> and <i>unsigned char</i> as a clarification to MPI 1.1; until then, users are advised that MPI implementations may not accept <i>MPI_CHAR</i> and <i>MPI_UNSIGNED_CHAR</i> as valid datatypes for <i>MPI_SUM</i> , <i>MPI_PROD</i> , etc. MPICH does allow these datatypes.</p>
 <h2>PERMANENT KEY VALUES</h2>
<p>These are the same in C and Fortran</p>

<dl> 
<dt><b>MPI_TAG_UB</b></dt> 
<dd>- Largest tag value</dd> 
<dt><b>MPI_HOST</b></dt> 
<dd>- Rank of process that is host, if any</dd> 
<dt><b>MPI_IO</b></dt> 
<dd>- Rank of process that can do I/O</dd> 
<dt><b>MPI_WTIME_IS_GLOBAL</b></dt> 
<dd>- Has value 1 if <i>MPI_WTIME</i> is globally synchronized.</dd> 
<dt><b>MPI_UNIVERSE_SIZE</b></dt> 
<dd>- Number of available processes. See the standard for a description of limitations on this value</dd> 
<dt><b>MPI_LASTUSEDCODE</b></dt> 
<dd>- Last used MPI error code (check - code or class?)</dd> 
<dt><b>MPI_APPNUM</b></dt> 
<dd>- Application number, starting from 0. See the standard for <i>MPI_COMM_SPAWN_MULTIPLE</i> and <i>mpiexec</i> for details  </dd>
</dl> <h2>NULL OBJECTS</h2>
<dl> 
<dt><b>MPI_COMM_NULL</b></dt> 
<dd>- Null communicator</dd> 
<dt><b>MPI_OP_NULL</b></dt> 
<dd>- Null operation</dd> 
<dt><b>MPI_GROUP_NULL</b></dt> 
<dd>- Null group</dd> 
<dt><b>MPI_DATATYPE_NULL</b></dt> 
<dd>- Null datatype</dd> 
<dt><b>MPI_REQUEST_NULL</b></dt> 
<dd>- Null request</dd> 
<dt><b>MPI_ERRHANDLER_NULL</b></dt> 
<dd>- Null error handler</dd> 
<dt><b>MPI_WIN_NULL</b></dt> 
<dd>- Null window handle</dd> 
<dt><b>MPI_FILE_NULL</b></dt> 
<dd>- Null file handle</dd> 
<dt><b>MPI_INFO_NULL</b></dt> 
<dd>- Null info handle</dd> 
<dt><b>MPI_MESSAGE_NULL</b></dt> 
<dd>- Null message handle</dd> 
<dt><b>MPI_ARGV_NULL</b></dt> 
<dd>- Empty ARGV value for spawn commands</dd> 
<dt><b>MPI_ARGVS_NULL</b></dt> 
<dd>- Empty ARGV array for spawn-multiple command</dd> 
<dt><b>MPI_T_ENUM_NULL</b></dt> 
<dd>- Null MPI_T enum</dd> 
<dt><b>MPI_T_CVAR_HANDLE_NULL</b></dt> 
<dd>- Null MPI_T control variable handle</dd> 
<dt><b>MPI_T_PVAR_HANDLE_NULL</b></dt> 
<dd>- Null MPI_T performance variable handle</dd> 
<dt><b>MPI_T_PVAR_SESSION_NULL</b></dt> 
<dd>- Null MPI_T performance variable session handle  </dd>
</dl> <h2>PREDEFINED CONSTANTS</h2>
<dl> 
<dt><b>MPI_MAX_PROCESSOR_NAME</b></dt> 
<dd>- Maximum length of name returned by <i>MPI_GET_PROCESSOR_NAME</i>  </dd> 
<dt><b>MPI_MAX_ERROR_STRING</b></dt> 
<dd>- Maximum length of string return by <i>MPI_ERROR_STRING</i>  </dd> 
<dt><b>MPI_MAX_LIBRARY_VERSION_STRING</b></dt> 
<dd>- Maximum length of string returned by <i>MPI_GET_LIBRARY_VERSION_STRING</i> ???</dd> 
<dt><b>MPI_MAX_PORT_NAME</b></dt> 
<dd>- Maximum length of a port</dd> 
<dt><b>MPI_MAX_OBJECT_NAME</b></dt> 
<dd>- Maximum length of an object (?)</dd> 
<dt><b>MPI_MAX_INFO_KEY</b></dt> 
<dd>- Maximum length of an info key</dd> 
<dt><b>MPI_MAX_INFO_VAL</b></dt> 
<dd>- Maximum length of an info value</dd> 
<dt><b>MPI_UNDEFINED</b></dt> 
<dd>- Used by many routines to indicated undefined or unknown integer value</dd> 
<dt><b>MPI_UNDEFINED_RANK</b></dt> 
<dd>- Unknown rank</dd> 
<dt><b>MPI_KEYVAL_INVALID</b></dt> 
<dd>- Special keyval that may be used to detect uninitialized keyvals.</dd> 
<dt><b>MPI_BSEND_OVERHEAD</b></dt> 
<dd>- Add this to the size of a <i>MPI_BSEND</i> buffer for each outstanding message</dd> 
<dt><b>MPI_PROC_NULL</b></dt> 
<dd>- This rank may be used to send or receive from no-one.</dd> 
<dt><b>MPI_ANY_SOURCE</b></dt> 
<dd>- In a receive, accept a message from anyone.</dd> 
<dt><b>MPI_ANY_TAG</b></dt> 
<dd>- In a receive, accept a message with any tag value.</dd> 
<dt><b>MPI_BOTTOM</b></dt> 
<dd>- May be used to indicate the bottom of the address space</dd> 
<dt><b>MPI_IN_PLACE</b></dt> 
<dd>- Special location for buffer in some collective communication routines</dd> 
<dt><b>MPI_BUFFER_AUTOMATIC</b></dt> 
<dd>- Use automatic (unlimited) buffering in buffered send</dd> 
<dt><b>MPI_VERSION</b></dt> 
<dd>- Numeric value of MPI version (e.g., 3)</dd> 
<dt><b>MPI_SUBVERSION</b></dt> 
<dd>- Numeric value of MPI subversion (e.g., 1)  </dd>
</dl> <h2>TOPOLOGY TYPES</h2>
<dl> 
<dt><b>MPI_CART</b></dt> 
<dd>- Cartesian grid</dd> 
<dt><b>MPI_GRAPH</b></dt> 
<dd>- General graph</dd> 
<dt><b>MPI_DIST_GRAPH</b></dt> 
<dd>- General distributed graph  </dd>
</dl> <h2>SPECIAL VALUES FOR DISTRIBUTED GRAPH</h2>
<dl> 
<dt><b>MPI_UNWEIGHTED</b></dt> 
<dd>- Indicates that the edges are unweighted</dd> 
<dt><b>MPI_WEIGHTS_EMPTY</b></dt> 
<dd>- Special address that indicates no array of weights information  </dd>
</dl> <h2>FILE MODES</h2>
<dl> 
<dt><b>MPI_MODE_RDONLY</b></dt> 
<dd>- Read only</dd> 
<dt><b>MPI_MODE_RDWR</b></dt> 
<dd>- Read and write</dd> 
<dt><b>MPI_MODE_WRONLY</b></dt> 
<dd>- Write only</dd> 
<dt><b>MPI_MODE_CREATE</b></dt> 
<dd>- Create the file if it does not exist</dd> 
<dt><b>MPI_MODE_EXCL</b></dt> 
<dd>- It is an error if creating a file that already exists</dd> 
<dt><b>MPI_MODE_DELETE_ON_CLOSE</b></dt> 
<dd>- Delete the file on close</dd> 
<dt><b>MPI_MODE_UNIQUE_OPEN</b></dt> 
<dd>- The file will not be concurrently opened elsewhere</dd> 
<dt><b>MPI_MODE_APPEND</b></dt> 
<dd>- The initial position of all file pointers is at the end of the file</dd> 
<dt><b>MPI_MODE_SEQUENTIAL</b></dt> 
<dd>- File will only be accessed sequentially  </dd>
</dl> <h2>FILE DISPLACEMENT</h2>
<dl> 
<dt><b>MPI_DISPLACEMENT_CURRENT</b></dt> 
<dd>- Use with files opened with mode <i>MPI_MODE_SEQUENTIAL</i> in calls to <i>MPI_FILE_SET_VIEW</i>   </dd>
</dl> <h2>FILE POSITIONING</h2>
<dl> 
<dt><b>MPI_SEEK_SET</b></dt> 
<dd>- Set the pointer to <i>offset</i>  </dd> 
<dt><b>MPI_SEEK_CUR</b></dt> 
<dd>- Set the pointer to the current position plus <i>offset</i>  </dd> 
<dt><b>MPI_SEEK_END</b></dt> 
<dd>- Set the pointer to the end of the file plus <i>offset</i>   </dd>
</dl> <h2>WINDOW ATTRIBUTES</h2>
<dl> 
<dt><b>MPI_WIN_BASE</b></dt> 
<dd>- window base address.</dd> 
<dt><b>MPI_WIN_SIZE</b></dt> 
<dd>- window size, in bytes</dd> 
<dt><b>MPI_WIN_DISP_UNIT</b></dt> 
<dd>- displacement unit associated with the window</dd> 
<dt><b>MPI_WIN_CREATE_FLAVOR</b></dt> 
<dd>- how the window was created</dd> 
<dt><b>MPI_WIN_MODEL</b></dt> 
<dd>- memory model for window  </dd>
</dl> <h2>WINDOW FLAVORS</h2>
<dl> 
<dt><b>MPI_WIN_FLAVOR_CREATE</b></dt> 
<dd>- Window was created with MPI_WIN_CREATE.</dd> 
<dt><b>MPI_WIN_FLAVOR_ALLOCATE</b></dt> 
<dd>- Window was created with MPI_WIN_ALLOCATE.</dd> 
<dt><b>MPI_WIN_FLAVOR_DYNAMIC</b></dt> 
<dd>- Window was created with MPI_WIN_CREATE_DYNAMIC.</dd> 
<dt><b>MPI_WIN_FLAVOR_SHARED</b></dt> 
<dd>- Window was created with MPI_WIN_ALLOCATE_SHARED.  </dd>
</dl> <h2>WINDOW MEMORY MODEL</h2>
<dl> 
<dt><b>MPI_WIN_SEPARATE</b></dt> 
<dd>- Separate public and private copies of window memory</dd> 
<dt><b>MPI_WIN_UNIFIED</b></dt> 
<dd>- The public and private copies are identical (by which we mean that updates are eventually observed without additional RMA operations)  </dd>
</dl> <h2>WINDOW LOCK TYPES</h2>
<dl> 
<dt><b>MPI_LOCK_EXCLUSIVE</b></dt> 
<dd>- Only one process at a time will execute accesses within the lock</dd> 
<dt><b>MPI_LOCK_SHARED</b></dt> 
<dd>- Not exclusive; multiple processes may execute accesses within the lock  </dd>
</dl> <h2>WINDOW ASSERTIONS</h2>
<p>See section 11.5 in MPI 3.1 for a detailed description of each of these assertion values.</p>
<dl> 
<dt><b>MPI_MODE_NOCHECK</b></dt> 
<dd>- The matching calls to MPI_WIN_POST or MPI_WIN_START have already completed, or no process holds or will attempt to acquire, a conflicting lock.</dd> 
<dt><b>MPI_MODE_NOSTORE</b></dt> 
<dd>- The local window has not been updated by stores since the last synchronization</dd> 
<dt><b>MPI_MODE_NOPUT</b></dt> 
<dd>- The local window will not be updated by put or accumulate until the next synchronization</dd> 
<dt><b>MPI_MODE_NOPRECEDE</b></dt> 
<dd>- The fence does not complete any locally issued RMA calls</dd> 
<dt><b>MPI_MODE_NOSUCCEED</b></dt> 
<dd>- The fence does not start any locally issued RMA calls  </dd>
</dl> <h2>PREDEFINED INFO OBJECT</h2>
<dl> 
<dt><b>MPI_INFO_ENV</b></dt> 
<dd>- Contains the execution environment  </dd>
</dl> <h2>MPI STATUS</h2>
<p>The <i>MPI_Status</i> datatype is a structure in C. The three elements for use by programmers are</p>
<dl> 
<dt><b>MPI_SOURCE</b></dt> 
<dd>- Who sent the message</dd> 
<dt><b>MPI_TAG</b></dt> 
<dd>- What tag the message was sent with</dd> 
<dt><b>MPI_ERROR</b></dt> 
<dd>- Any error return (only when the error returned by the routine has error class <i>MPI_ERR_IN_STATUS</i> )  </dd> 
<dt><b>MPI_STATUS_IGNORE</b></dt> 
<dd>- Ignore a single <i>MPI_Status</i> argument</dd> 
<dt><b>MPI_STATUSES_IGNORE</b></dt> 
<dd>- Ignore an array of <i>MPI_Status</i>   </dd>
</dl> <h2>SPECIAL VALUE FOR ERROR CODES ARRAY</h2>
<dl> 
<dt><b>MPI_ERRCODES_IGNORE</b></dt> 
<dd>- Ignore an array of error codes  </dd>
</dl> <h2>MPI_T CONSTANTS</h2>
<dl> 
<dt><b>MPI_T_VERBOSITY_USER_BASIC</b></dt> 
<dd>- Basic information of interest to users</dd> 
<dt><b>MPI_T_VERBOSITY_USER_DETAIL</b></dt> 
<dd>- Detailed information of interest to users</dd> 
<dt><b>MPI_T_VERBOSITY_USER_ALL</b></dt> 
<dd>- All remaining information of interest to users</dd> 
<dt><b>MPI_T_VERBOSITY_TUNER_BASIC</b></dt> 
<dd>- Basic information required for tuning</dd> 
<dt><b>MPI_T_VERBOSITY_TUNER_DETAIL</b></dt> 
<dd>- Detailed information required for tuning</dd> 
<dt><b>MPI_T_VERBOSITY_TUNER_ALL</b></dt> 
<dd>- All remaining information required for tuning</dd> 
<dt><b>MPI_T_VERBOSITY_MPIDEV_BASIC</b></dt> 
<dd>- Basic information for MPI implementors   </dd> 
<dt><b>MPI_T_VERBOSITY_MPIDEV_DETAIL</b></dt> 
<dd>- Detailed information for MPI implementors</dd> 
<dt><b>MPI_T_VERBOSITY_MPIDEV_ALL</b></dt> 
<dd>- All remaining information for MPI implementors</dd> 
<dt><b>MPI_T_BIND_NO_OBJECT</b></dt> 
<dd>- Applies globally to entire MPI process</dd> 
<dt><b>MPI_T_BIND_MPI_COMM</b></dt> 
<dd>- MPI communicators</dd> 
<dt><b>MPI_T_BIND_MPI_DATATYPE</b></dt> 
<dd>- MPI datatypes</dd> 
<dt><b>MPI_T_BIND_MPI_ERRHANDLER</b></dt> 
<dd>- MPI error handlers</dd> 
<dt><b>MPI_T_BIND_MPI_FILE</b></dt> 
<dd>- MPI file handles</dd> 
<dt><b>MPI_T_BIND_MPI_GROUP</b></dt> 
<dd>- MPI groups</dd> 
<dt><b>MPI_T_BIND_MPI_OP</b></dt> 
<dd>- MPI reduction operators</dd> 
<dt><b>MPI_T_BIND_MPI_REQUEST</b></dt> 
<dd>- MPI requests</dd> 
<dt><b>MPI_T_BIND_MPI_WIN</b></dt> 
<dd>- MPI windows for one-sided communication</dd> 
<dt><b>MPI_T_BIND_MPI_MESSAGE</b></dt> 
<dd>- MPI message object</dd> 
<dt><b>MPI_T_BIND_MPI_INFO</b></dt> 
<dd>- MPI info object</dd> 
<dt><b>MPI_T_BIND_MPI_SESSION</b></dt> 
<dd>- MPI session object</dd> 
<dt><b>MPI_T_SCOPE_CONSTANT</b></dt> 
<dd>- read-only, value is constant</dd> 
<dt><b>MPI_T_SCOPE_READONLY</b></dt> 
<dd>- read-only, cannot be written, but can change</dd> 
<dt><b>MPI_T_SCOPE_LOCAL</b></dt> 
<dd>- may be writeable, writing is a local operation</dd> 
<dt><b>MPI_T_SCOPE_GROUP</b></dt> 
<dd>- may be writeable, must be done to a group of processes, all processes in a group must be set to consistent values</dd> 
<dt><b>MPI_T_SCOPE_GROUP_EQ</b></dt> 
<dd>- may be writeable, must be done to a group of processes, all processes in a group must be set to the same value</dd> 
<dt><b>MPI_T_SCOPE_ALL</b></dt> 
<dd>- may be writeable, must be done to all processes, all connected processes must be set to consistent values</dd> 
<dt><b>MPI_T_SCOPE_ALL_EQ</b></dt> 
<dd>- may be writeable, must be done to all processes, all connected processes must be set to the same value</dd> 
<dt><b>MPI_T_PVAR_CLASS_STATE</b></dt> 
<dd>- set of discrete states (MPI_INT)</dd> 
<dt><b>MPI_T_PVAR_CLASS_LEVEL</b></dt> 
<dd>- utilization level of a resource</dd> 
<dt><b>MPI_T_PVAR_CLASS_SIZE</b></dt> 
<dd>- size of a resource</dd> 
<dt><b>MPI_T_PVAR_CLASS_PERCENTAGE</b></dt> 
<dd>- percentage utilization of a resource</dd> 
<dt><b>MPI_T_PVAR_CLASS_HIGHWATERMARK</b></dt> 
<dd>- high watermark of a resource</dd> 
<dt><b>MPI_T_PVAR_CLASS_LOWWATERMARK</b></dt> 
<dd>- low watermark of a resource</dd> 
<dt><b>MPI_T_PVAR_CLASS_COUNTER</b></dt> 
<dd>- number of occurrences of an event</dd> 
<dt><b>MPI_T_PVAR_CLASS_AGGREGATE</b></dt> 
<dd>- aggregate value over an event (e.g., sum of all memory allocations)</dd> 
<dt><b>MPI_T_PVAR_CLASS_TIMER</b></dt> 
<dd>- aggretate time spent executing event</dd> 
<dt><b>MPI_T_PVAR_CLASS_GENERIC</b></dt> 
<dd>- used for any other time of performance variable  </dd>
</dl> <h2>THREAD LEVELS</h2>
<dl> 
<dt><b>MPI_THREAD_SINGLE</b></dt> 
<dd>- Only one thread executes</dd> 
<dt><b>MPI_THREAD_FUNNELED</b></dt> 
<dd>- Only the main thread makes MPI calls</dd> 
<dt><b>MPI_THREAD_SERIALIZED</b></dt> 
<dd>- Only one thread at a time makes MPI calls</dd> 
<dt><b>MPI_THREAD_MULTIPLE</b></dt> 
<dd>- Multiple threads may make MPI calls  </dd>
</dl> <h2>SPECIAL MPI TYPES AND FUNCTIONS</h2>
<dl> 
<dt><b>MPI_Aint</b></dt> 
<dd>- C type that holds any valid address.</dd> 
<dt><b>MPI_Count</b></dt> 
<dd>- C type that holds any valid count.</dd> 
<dt><b>MPI_Offset</b></dt> 
<dd>- C type that holds any valid file offset.</dd> 
<dt><b>MPI_Handler_function</b></dt> 
<dd>- C function for handling errors (see <i>MPI_Errhandler_create</i> ) .</dd> 
<dt><b>MPI_User_function</b></dt> 
<dd>- C function to combine values (see collective operations and <i>MPI_Op_create</i> )</dd> 
<dt><b>MPI_Copy_function</b></dt> 
<dd>- Function to copy attributes (see <i>MPI_Keyval_create</i> )</dd> 
<dt><b>MPI_Delete_function</b></dt> 
<dd>- Function to delete attributes (see <i>MPI_Keyval_create</i> )</dd> 
<dt><b>MPI_ERRORS_ARE_FATAL</b></dt> 
<dd>- Error handler that forces exit on error</dd> 
<dt><b>MPI_ERRORS_RETURN</b></dt> 
<dd>- Error handler that returns error codes (as value of MPI routine in C and through last argument in Fortran)</dd> 
<dt><b>MPI_ERRORS_ABORT</b></dt> 
<dd>- Error handler that forces exit on error (only aborts local process if the error handler is invoked on a session)  </dd>
</dl> <h2>MPI ATTRIBUTE DEFAULT FUNCTIONS</h2>
<dl> 
<dt><b>MPI_COMM_NULL_COPY_FN</b></dt> 
<dd>- Predefined attribute copy function for communicators</dd> 
<dt><b>MPI_COMM_NULL_DELETE_FN</b></dt> 
<dd>- Predefined attribute delete function for communicators</dd> 
<dt><b>MPI_COMM_DUP_FN</b></dt> 
<dd>- Predefined attribute duplicate function for communicators</dd> 
<dt><b>MPI_WIN_NULL_COPY_FN</b></dt> 
<dd>- Predefined attribute copy function for windows</dd> 
<dt><b>MPI_WIN_NULL_DELETE_FN</b></dt> 
<dd>- Predefined attribute delete function for windows</dd> 
<dt><b>MPI_WIN_DUP_FN</b></dt> 
<dd>- Predefined attribute duplicate function for windows</dd> 
<dt><b>MPI_TYPE_NULL_COPY_FN</b></dt> 
<dd>- Predefined attribute copy function for datatypes</dd> 
<dt><b>MPI_TYPE_NULL_DELETE_FN</b></dt> 
<dd>- Predefined attribute delete function for datatypes</dd> 
<dt><b>MPI_TYPE_DUP_FN</b></dt> 
<dd>- Predefined attribute duplicate function for datatypes  </dd>
</dl> <h2>MPI-1 ATTRIBUTE DEFAULT FUNCTIONS</h2>
<dl> 
<dt><b>MPI_NULL_COPY_FN</b></dt> 
<dd>- Predefined copy function</dd> 
<dt><b>MPI_NULL_DELETE_FN</b></dt> 
<dd>- Predefined delete function</dd> 
<dt><b>MPI_DUP_FN</b></dt> 
<dd>- Predefined duplication function  </dd>
</dl> <h2>MPI ERROR CLASSES</h2>
<dl> 
<dt><b>MPI_SUCCESS</b></dt> 
<dd>- Successful return code</dd> 
<dt><b>MPI_ERR_BUFFER</b></dt> 
<dd>- Invalid buffer pointer</dd> 
<dt><b>MPI_ERR_COUNT</b></dt> 
<dd>- Invalid count argument</dd> 
<dt><b>MPI_ERR_TYPE</b></dt> 
<dd>- Invalid datatype argument</dd> 
<dt><b>MPI_ERR_TAG</b></dt> 
<dd>- Invalid tag argument</dd> 
<dt><b>MPI_ERR_COMM</b></dt> 
<dd>- Invalid communicator</dd> 
<dt><b>MPI_ERR_RANK</b></dt> 
<dd>- Invalid rank</dd> 
<dt><b>MPI_ERR_ROOT</b></dt> 
<dd>- Invalid root</dd> 
<dt><b>MPI_ERR_GROUP</b></dt> 
<dd>- Null group passed to function</dd> 
<dt><b>MPI_ERR_OP</b></dt> 
<dd>- Invalid operation</dd> 
<dt><b>MPI_ERR_TOPOLOGY</b></dt> 
<dd>- Invalid topology</dd> 
<dt><b>MPI_ERR_DIMS</b></dt> 
<dd>- Illegal dimension argument</dd> 
<dt><b>MPI_ERR_ARG</b></dt> 
<dd>- Invalid argument</dd> 
<dt><b>MPI_ERR_UNKNOWN</b></dt> 
<dd>- Unknown error</dd> 
<dt><b>MPI_ERR_TRUNCATE</b></dt> 
<dd>- Message truncated on receive</dd> 
<dt><b>MPI_ERR_OTHER</b></dt> 
<dd>- Other error; use Error_string</dd> 
<dt><b>MPI_ERR_INTERN</b></dt> 
<dd>- Internal error code</dd> 
<dt><b>MPI_ERR_IN_STATUS</b></dt> 
<dd>- Look in status for error value</dd> 
<dt><b>MPI_ERR_PENDING</b></dt> 
<dd>- Pending request</dd> 
<dt><b>MPI_ERR_REQUEST</b></dt> 
<dd>- Invalid mpi_request handle</dd> 
<dt><b>MPI_ERR_ACCESS</b></dt> 
<dd>- Permission denied</dd> 
<dt><b>MPI_ERR_AMODE</b></dt> 
<dd>- Error related to the amode passed to <i>MPI_FILE_OPEN</i>  </dd> 
<dt><b>MPI_ERR_BAD_FILE</b></dt> 
<dd>- Invalid file name (e.g., path name too long)</dd> 
<dt><b>MPI_ERR_CONVERSION</b></dt> 
<dd>- An error occurred in a user supplied data conversion function</dd> 
<dt><b>MPI_ERR_DUP_DATAREP</b></dt> 
<dd>- Conversion functions could not be registered because a data representation identifier that was already defined was passed to <i>MPI_REGISTER_DATAREP</i>  </dd> 
<dt><b>MPI_ERR_FILE_EXISTS</b></dt> 
<dd>- File exists</dd> 
<dt><b>MPI_ERR_FILE_IN_USE</b></dt> 
<dd>- File operation could not be completed, as the file is currently open by some process</dd> 
<dt><b>MPI_ERR_FILE</b></dt> 
<dd>- Invalid file handle</dd> 
<dt><b>MPI_ERR_IO</b></dt> 
<dd>- Other I/O error</dd> 
<dt><b>MPI_ERR_NO_SPACE</b></dt> 
<dd>- Not enough space</dd> 
<dt><b>MPI_ERR_NO_SUCH_FILE</b></dt> 
<dd>- File does not exist</dd> 
<dt><b>MPI_ERR_READ_ONLY</b></dt> 
<dd>- Read-only file or file system</dd> 
<dt><b>MPI_ERR_UNSUPPORTED_DATAREP</b></dt> 
<dd>- Unsupported datarep passed to <i>MPI_FILE_SET_VIEW</i>  </dd> 
<dt><b>MPI_ERR_INFO</b></dt> 
<dd>- Invalid info argument</dd> 
<dt><b>MPI_ERR_INFO_KEY</b></dt> 
<dd>- Key longer than MPI_MAX_INFO_KEY</dd> 
<dt><b>MPI_ERR_INFO_VALUE</b></dt> 
<dd>- Value longer than MPI_MAX_INFO_VAL</dd> 
<dt><b>MPI_ERR_INFO_NOKEY</b></dt> 
<dd>- Invalid key passed to MPI_INFO_DELETE</dd> 
<dt><b>MPI_ERR_NAME</b></dt> 
<dd>- Invalid service name passed to MPI_LOOKUP_NAME</dd> 
<dt><b>MPI_ERR_NO_MEM</b></dt> 
<dd>- Alloc_mem could not allocate memory</dd> 
<dt><b>MPI_ERR_NOT_SAME</b></dt> 
<dd>- Collective argument not identical on all processes, or collective routines called in a different order by different processes</dd> 
<dt><b>MPI_ERR_PORT</b></dt> 
<dd>- Invalid port name passed to MPI_COMM_CONNECT</dd> 
<dt><b>MPI_ERR_QUOTA</b></dt> 
<dd>- Quota exceeded</dd> 
<dt><b>MPI_ERR_SERVICE</b></dt> 
<dd>- Invalid service name passed to MPI_UNPUBLISH_NAME</dd> 
<dt><b>MPI_ERR_SPAWN</b></dt> 
<dd>- Error in spawning processes</dd> 
<dt><b>MPI_ERR_UNSUPPORTED_OPERATION</b></dt> 
<dd>- Unsupported operation, such as seeking on a file which supports sequential access only</dd> 
<dt><b>MPI_ERR_WIN</b></dt> 
<dd>- Invalid win argument</dd> 
<dt><b>MPI_ERR_BASE</b></dt> 
<dd>- Invalid base passed to MPI_FREE_MEM</dd> 
<dt><b>MPI_ERR_LOCKTYPE</b></dt> 
<dd>- Invalid locktype argument</dd> 
<dt><b>MPI_ERR_KEYVAL</b></dt> 
<dd>- Erroneous attribute key</dd> 
<dt><b>MPI_ERR_RMA_CONFLICT</b></dt> 
<dd>- Conflicting accesses to window</dd> 
<dt><b>MPI_ERR_RMA_SYNC</b></dt> 
<dd>- Wrong synchronization of RMA calls</dd> 
<dt><b>MPI_ERR_SIZE</b></dt> 
<dd>- Invalid size argument</dd> 
<dt><b>MPI_ERR_DISP</b></dt> 
<dd>- Invalid disp argument</dd> 
<dt><b>MPI_ERR_ASSERT</b></dt> 
<dd>- Invalid assert argument</dd> 
<dt><b>MPI_ERR_RMA_RANGE</b></dt> 
<dd>- Target memory is not part of the window (in the case of a window created with MPI_WIN_CREATE_DYNAMIC, target memory is not attached)</dd> 
<dt><b>MPI_ERR_RMA_ATTACH</b></dt> 
<dd>- Memory cannot be attached (e.g., because of resource exhaustion)</dd> 
<dt><b>MPI_ERR_RMA_SHARED</b></dt> 
<dd>- Memory cannot be shared (e.g., some process in the group of the specified communicator cannot expose shared memory)</dd> 
<dt><b>MPI_ERR_RMA_FLAVOR</b></dt> 
<dd>- Passed window has the wrong flavor for the</dd> 
<dt><b>MPI_ERR_SESSION</b></dt> 
<dd>- Invalid session argument</dd> 
<dt><b>MPI_ERR_PROC_ABORTED</b></dt> 
<dd>- Trying to communicate with aborted processes</dd> 
<dt><b>MPI_ERR_VALUE_TOO_LARGE</b></dt> 
<dd>- Value is too large to store</dd> 
<dt><b>MPI_ERR_ERRHANDLER</b></dt> 
<dd>- Invalid error handler argument called function</dd> 
<dt><b>MPI_ERR_LASTCODE</b></dt> 
<dd>- Last error code -- always at end  </dd>
</dl> <h2>ERROR CODES FOR MPI_T</h2>
<dl> 
<dt><b>MPI_T_ERR_MEMORY</b></dt> 
<dd>- Out of memory</dd> 
<dt><b>MPI_T_ERR_NOT_INITIALIZED</b></dt> 
<dd>- Interface not initialized</dd> 
<dt><b>MPI_T_ERR_CANNOT_INIT</b></dt> 
<dd>- Interface not in the state to be initialized</dd> 
<dt><b>MPI_T_ERR_INVALID_INDEX</b></dt> 
<dd>- The index is invalid or has been deleted</dd> 
<dt><b>MPI_T_ERR_INVALID_HANDLE</b></dt> 
<dd>- The handle is invalid</dd> 
<dt><b>MPI_T_ERR_OUT_OF_HANDLES</b></dt> 
<dd>- No more handles available</dd> 
<dt><b>MPI_T_ERR_OUT_OF_SESSIONS</b></dt> 
<dd>- No more sessions available</dd> 
<dt><b>MPI_T_ERR_INVALID_SESSION</b></dt> 
<dd>- Session argument is not valid</dd> 
<dt><b>MPI_T_ERR_CVAR_SET_NOT_NOW</b></dt> 
<dd>- Cvar cannot be set at this moment</dd> 
<dt><b>MPI_T_ERR_CVAR_SET_NEVER</b></dt> 
<dd>- Cvar cannot be set until end of execution</dd> 
<dt><b>MPI_T_ERR_PVAR_NO_STARTSTOP</b></dt> 
<dd>- Pvar can't be started or stopped</dd> 
<dt><b>MPI_T_ERR_PVAR_NO_WRITE</b></dt> 
<dd>- Pvar can't be written or reset</dd> 
<dt><b>MPI_T_ERR_PVAR_NO_ATOMIC</b></dt> 
<dd>- Pvar can't be R/W atomically</dd> 
<dt><b>MPI_T_ERR_INVALID_NAME</b></dt> 
<dd>- Name doesn't match</dd> 
<dt><b>MPI_T_ERR_INVALID</b></dt> 
<dd>- Invalid use of the interface or bad parameter values(s)  </dd>
</dl>
