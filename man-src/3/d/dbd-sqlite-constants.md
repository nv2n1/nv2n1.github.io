---
title: "DBD::SQLite::Constants(3)"
name: "dbd-sqlite-constants"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbd-sqlite-constants/"
description: "DBD::SQLite::Constants – common SQLite constants"
---

<p>DBD::SQLite::Constants – common SQLite constants</p> <h2>SYNOPSIS</h2>
<pre><code>  DBD::SQLite::Constants qw/:result_codes/;</code></pre><h2>DESCRIPTION</h2>
<p>You can import necessary SQLite constants from this module. Available tags are &quot;all&quot;, &quot;allowed_return_values_from_sqlite3_txn_state&quot;, &quot;authorizer_action_codes&quot;, &quot;authorizer_return_codes&quot;, &quot;version&quot; (&quot;compile_time_library_version_numbers&quot;), &quot;database_connection_configuration_options&quot;, &quot;dbd_sqlite_string_mode&quot;, &quot;extended_result_codes&quot;, &quot;file_open&quot; (&quot;flags_for_file_open_operations&quot;), &quot;flags_for_sqlite3_setlk_timeout&quot;, &quot;function_flags&quot;, &quot;datatypes&quot; (&quot;fundamental_datatypes&quot;), &quot;result_codes&quot;, &quot;run_time_limit_categories&quot;. See &lt;http://sqlite.org/c3ref/constlist.html&gt; for the complete list of constants.</p>
<p>This module does not export anything by default.</p> <h2>CONSTANTS</h2> <h3>allowed_return_values_from_sqlite3_txn_state</h3>
<dl> 
<dt>SQLITE_TXN_NONE</dt> 
 
<dt>SQLITE_TXN_READ</dt> 
 
<dt>SQLITE_TXN_WRITE</dt> 

</dl> <h3>authorizer_action_codes</h3>
<dl> 
<dt>SQLITE_CREATE_INDEX</dt> 
 
<dt>SQLITE_CREATE_TABLE</dt> 
 
<dt>SQLITE_CREATE_TEMP_INDEX</dt> 
 
<dt>SQLITE_CREATE_TEMP_TABLE</dt> 
 
<dt>SQLITE_CREATE_TEMP_TRIGGER</dt> 
 
<dt>SQLITE_CREATE_TEMP_VIEW</dt> 
 
<dt>SQLITE_CREATE_TRIGGER</dt> 
 
<dt>SQLITE_CREATE_VIEW</dt> 
 
<dt>SQLITE_DELETE</dt> 
 
<dt>SQLITE_DROP_INDEX</dt> 
 
<dt>SQLITE_DROP_TABLE</dt> 
 
<dt>SQLITE_DROP_TEMP_INDEX</dt> 
 
<dt>SQLITE_DROP_TEMP_TABLE</dt> 
 
<dt>SQLITE_DROP_TEMP_TRIGGER</dt> 
 
<dt>SQLITE_DROP_TEMP_VIEW</dt> 
 
<dt>SQLITE_DROP_TRIGGER</dt> 
 
<dt>SQLITE_DROP_VIEW</dt> 
 
<dt>SQLITE_INSERT</dt> 
 
<dt>SQLITE_PRAGMA</dt> 
 
<dt>SQLITE_READ</dt> 
 
<dt>SQLITE_SELECT</dt> 
 
<dt>SQLITE_TRANSACTION</dt> 
 
<dt>SQLITE_UPDATE</dt> 
 
<dt>SQLITE_ATTACH</dt> 
 
<dt>SQLITE_DETACH</dt> 
 
<dt>SQLITE_ALTER_TABLE</dt> 
 
<dt>SQLITE_REINDEX</dt> 
 
<dt>SQLITE_ANALYZE</dt> 
 
<dt>SQLITE_CREATE_VTABLE</dt> 
 
<dt>SQLITE_DROP_VTABLE</dt> 
 
<dt>SQLITE_FUNCTION</dt> 
 
<dt>SQLITE_COPY</dt> 
 
<dt>SQLITE_SAVEPOINT</dt> 
 
<dt>SQLITE_RECURSIVE</dt> 

</dl> <h3>authorizer_return_codes</h3>
<dl> 
<dt>SQLITE_DENY</dt> 
 
<dt>SQLITE_IGNORE</dt> 

</dl> <h3>version (compile_time_library_version_numbers)</h3>
<dl> 
<dt>SQLITE_VERSION_NUMBER</dt> 

</dl> <h3>database_connection_configuration_options</h3>
<dl> 
<dt>SQLITE_DBCONFIG_LOOKASIDE</dt> 
 
<dt>SQLITE_DBCONFIG_ENABLE_FKEY</dt> 
 
<dt>SQLITE_DBCONFIG_ENABLE_TRIGGER</dt> 
 
<dt>SQLITE_DBCONFIG_ENABLE_FTS3_TOKENIZER</dt> 
 
<dt>SQLITE_DBCONFIG_ENABLE_LOAD_EXTENSION</dt> 
 
<dt>SQLITE_DBCONFIG_MAINDBNAME</dt> 
 
<dt>SQLITE_DBCONFIG_NO_CKPT_ON_CLOSE</dt> 
 
<dt>SQLITE_DBCONFIG_ENABLE_QPSG</dt> 
 
<dt>SQLITE_DBCONFIG_TRIGGER_EQP</dt> 
 
<dt>SQLITE_DBCONFIG_MAX</dt> 
 
<dt>SQLITE_DBCONFIG_RESET_DATABASE</dt> 
 
<dt>SQLITE_DBCONFIG_DEFENSIVE</dt> 
 
<dt>SQLITE_DBCONFIG_WRITABLE_SCHEMA</dt> 
 
<dt>SQLITE_DBCONFIG_LEGACY_ALTER_TABLE</dt> 
 
<dt>SQLITE_DBCONFIG_DQS_DML</dt> 
 
<dt>SQLITE_DBCONFIG_DQS_DDL</dt> 
 
<dt>SQLITE_DBCONFIG_ENABLE_VIEW</dt> 
 
<dt>SQLITE_DBCONFIG_LEGACY_FILE_FORMAT</dt> 
 
<dt>SQLITE_DBCONFIG_TRUSTED_SCHEMA</dt> 
 
<dt>SQLITE_DBCONFIG_STMT_SCANSTATUS</dt> 
 
<dt>SQLITE_DBCONFIG_REVERSE_SCANORDER</dt> 
 
<dt>SQLITE_DBCONFIG_ENABLE_ATTACH_CREATE</dt> 
 
<dt>SQLITE_DBCONFIG_ENABLE_ATTACH_WRITE</dt> 
 
<dt>SQLITE_DBCONFIG_ENABLE_COMMENTS</dt> 

</dl> <h3>dbd_sqlite_string_mode</h3>
<dl> 
<dt>DBD_SQLITE_STRING_MODE_PV</dt> 
 
<dt>DBD_SQLITE_STRING_MODE_BYTES</dt> 
 
<dt>DBD_SQLITE_STRING_MODE_UNICODE_NAIVE</dt> 
 
<dt>DBD_SQLITE_STRING_MODE_UNICODE_FALLBACK</dt> 
 
<dt>DBD_SQLITE_STRING_MODE_UNICODE_STRICT</dt> 

</dl> <h3>extended_result_codes</h3>
<dl> 
<dt>SQLITE_IOERR_LOCK</dt> 
 
<dt>SQLITE_IOERR_READ</dt> 
 
<dt>SQLITE_IOERR_SHORT_READ</dt> 
 
<dt>SQLITE_IOERR_WRITE</dt> 
 
<dt>SQLITE_IOERR_FSYNC</dt> 
 
<dt>SQLITE_IOERR_DIR_FSYNC</dt> 
 
<dt>SQLITE_IOERR_TRUNCATE</dt> 
 
<dt>SQLITE_IOERR_FSTAT</dt> 
 
<dt>SQLITE_IOERR_UNLOCK</dt> 
 
<dt>SQLITE_IOERR_RDLOCK</dt> 
 
<dt>SQLITE_IOERR_DELETE</dt> 
 
<dt>SQLITE_IOERR_BLOCKED</dt> 
 
<dt>SQLITE_IOERR_NOMEM</dt> 
 
<dt>SQLITE_IOERR_ACCESS</dt> 
 
<dt>SQLITE_IOERR_CHECKRESERVEDLOCK</dt> 
 
<dt>SQLITE_IOERR_CLOSE</dt> 
 
<dt>SQLITE_IOERR_DIR_CLOSE</dt> 
 
<dt>SQLITE_LOCKED_SHAREDCACHE</dt> 
 
<dt>SQLITE_IOERR_SHMOPEN</dt> 
 
<dt>SQLITE_IOERR_SHMSIZE</dt> 
 
<dt>SQLITE_IOERR_SHMLOCK</dt> 
 
<dt>SQLITE_BUSY_RECOVERY</dt> 
 
<dt>SQLITE_CANTOPEN_NOTEMPDIR</dt> 
 
<dt>SQLITE_IOERR_SHMMAP</dt> 
 
<dt>SQLITE_IOERR_SEEK</dt> 
 
<dt>SQLITE_CORRUPT_VTAB</dt> 
 
<dt>SQLITE_READONLY_RECOVERY</dt> 
 
<dt>SQLITE_READONLY_CANTLOCK</dt> 
 
<dt>SQLITE_ABORT_ROLLBACK</dt> 
 
<dt>SQLITE_CANTOPEN_ISDIR</dt> 
 
<dt>SQLITE_IOERR_DELETE_NOENT</dt> 
 
<dt>SQLITE_CANTOPEN_FULLPATH</dt> 
 
<dt>SQLITE_READONLY_ROLLBACK</dt> 
 
<dt>SQLITE_CONSTRAINT_CHECK</dt> 
 
<dt>SQLITE_CONSTRAINT_COMMITHOOK</dt> 
 
<dt>SQLITE_CONSTRAINT_FOREIGNKEY</dt> 
 
<dt>SQLITE_CONSTRAINT_FUNCTION</dt> 
 
<dt>SQLITE_CONSTRAINT_NOTNULL</dt> 
 
<dt>SQLITE_CONSTRAINT_PRIMARYKEY</dt> 
 
<dt>SQLITE_CONSTRAINT_TRIGGER</dt> 
 
<dt>SQLITE_CONSTRAINT_UNIQUE</dt> 
 
<dt>SQLITE_CONSTRAINT_VTAB</dt> 
 
<dt>SQLITE_IOERR_MMAP</dt> 
 
<dt>SQLITE_NOTICE_RECOVER_WAL</dt> 
 
<dt>SQLITE_NOTICE_RECOVER_ROLLBACK</dt> 
 
<dt>SQLITE_IOERR_GETTEMPPATH</dt> 
 
<dt>SQLITE_BUSY_SNAPSHOT</dt> 
 
<dt>SQLITE_WARNING_AUTOINDEX</dt> 
 
<dt>SQLITE_IOERR_CONVPATH</dt> 
 
<dt>SQLITE_CANTOPEN_CONVPATH</dt> 
 
<dt>SQLITE_CONSTRAINT_ROWID</dt> 
 
<dt>SQLITE_READONLY_DBMOVED</dt> 
 
<dt>SQLITE_AUTH_USER</dt> 
 
<dt>SQLITE_IOERR_VNODE</dt> 
 
<dt>SQLITE_IOERR_AUTH</dt> 
 
<dt>SQLITE_IOERR_BEGIN_ATOMIC</dt> 
 
<dt>SQLITE_IOERR_COMMIT_ATOMIC</dt> 
 
<dt>SQLITE_IOERR_ROLLBACK_ATOMIC</dt> 
 
<dt>SQLITE_ERROR_MISSING_COLLSEQ</dt> 
 
<dt>SQLITE_ERROR_RETRY</dt> 
 
<dt>SQLITE_READONLY_CANTINIT</dt> 
 
<dt>SQLITE_READONLY_DIRECTORY</dt> 
 
<dt>SQLITE_LOCKED_VTAB</dt> 
 
<dt>SQLITE_CORRUPT_SEQUENCE</dt> 
 
<dt>SQLITE_ERROR_SNAPSHOT</dt> 
 
<dt>SQLITE_CANTOPEN_DIRTYWAL</dt> 
 
<dt>SQLITE_CANTOPEN_SYMLINK</dt> 
 
<dt>SQLITE_CONSTRAINT_PINNED</dt> 
 
<dt>SQLITE_OK_SYMLINK</dt> 
 
<dt>SQLITE_IOERR_DATA</dt> 
 
<dt>SQLITE_BUSY_TIMEOUT</dt> 
 
<dt>SQLITE_CORRUPT_INDEX</dt> 
 
<dt>SQLITE_IOERR_CORRUPTFS</dt> 
 
<dt>SQLITE_CONSTRAINT_DATATYPE</dt> 
 
<dt>SQLITE_NOTICE_RBU</dt> 
 
<dt>SQLITE_IOERR_IN_PAGE</dt> 
 
<dt>SQLITE_ERROR_RESERVESIZE</dt> 
 
<dt>SQLITE_ERROR_KEY</dt> 
 
<dt>SQLITE_ERROR_UNABLE</dt> 
 
<dt>SQLITE_IOERR_BADKEY</dt> 
 
<dt>SQLITE_IOERR_CODEC</dt> 

</dl> <h3>file_open (flags_for_file_open_operations)</h3>
<dl> 
<dt>SQLITE_OPEN_READONLY</dt> 
 
<dt>SQLITE_OPEN_READWRITE</dt> 
 
<dt>SQLITE_OPEN_CREATE</dt> 
 
<dt>SQLITE_OPEN_NOMUTEX</dt> 
 
<dt>SQLITE_OPEN_FULLMUTEX</dt> 
 
<dt>SQLITE_OPEN_SHAREDCACHE</dt> 
 
<dt>SQLITE_OPEN_PRIVATECACHE</dt> 
 
<dt>SQLITE_OPEN_URI</dt> 
 
<dt>SQLITE_OPEN_MEMORY</dt> 
 
<dt>SQLITE_OPEN_NOFOLLOW</dt> 
 
<dt>SQLITE_OPEN_SUPER_JOURNAL</dt> 
 
<dt>SQLITE_OPEN_EXRESCODE</dt> 

</dl> <h3>flags_for_sqlite3_setlk_timeout</h3>
<dl> 
<dt>SQLITE_SETLK_BLOCK_ON_CONNECT</dt> 

</dl> <h3>function_flags</h3>
<dl> 
<dt>SQLITE_DETERMINISTIC</dt> 
 
<dt>SQLITE_DIRECTONLY</dt> 
 
<dt>SQLITE_SUBTYPE</dt> 
 
<dt>SQLITE_INNOCUOUS</dt> 
 
<dt>SQLITE_RESULT_SUBTYPE</dt> 
 
<dt>SQLITE_SELFORDER1</dt> 

</dl> <h3>datatypes (fundamental_datatypes)</h3>
<dl> 
<dt>SQLITE_INTEGER</dt> 
 
<dt>SQLITE_FLOAT</dt> 
 
<dt>SQLITE_BLOB</dt> 
 
<dt>SQLITE_NULL</dt> 
 
<dt>SQLITE_TEXT</dt> 

</dl> <h3>result_codes</h3>
<dl> 
<dt>SQLITE_OK</dt> 
 
<dt>SQLITE_ERROR</dt> 
 
<dt>SQLITE_INTERNAL</dt> 
 
<dt>SQLITE_PERM</dt> 
 
<dt>SQLITE_ABORT</dt> 
 
<dt>SQLITE_BUSY</dt> 
 
<dt>SQLITE_LOCKED</dt> 
 
<dt>SQLITE_NOMEM</dt> 
 
<dt>SQLITE_READONLY</dt> 
 
<dt>SQLITE_INTERRUPT</dt> 
 
<dt>SQLITE_IOERR</dt> 
 
<dt>SQLITE_CORRUPT</dt> 
 
<dt>SQLITE_NOTFOUND</dt> 
 
<dt>SQLITE_FULL</dt> 
 
<dt>SQLITE_CANTOPEN</dt> 
 
<dt>SQLITE_PROTOCOL</dt> 
 
<dt>SQLITE_EMPTY</dt> 
 
<dt>SQLITE_SCHEMA</dt> 
 
<dt>SQLITE_TOOBIG</dt> 
 
<dt>SQLITE_CONSTRAINT</dt> 
 
<dt>SQLITE_MISMATCH</dt> 
 
<dt>SQLITE_MISUSE</dt> 
 
<dt>SQLITE_NOLFS</dt> 
 
<dt>SQLITE_AUTH</dt> 
 
<dt>SQLITE_FORMAT</dt> 
 
<dt>SQLITE_RANGE</dt> 
 
<dt>SQLITE_NOTADB</dt> 
 
<dt>SQLITE_ROW</dt> 
 
<dt>SQLITE_DONE</dt> 
 
<dt>SQLITE_NOTICE</dt> 
 
<dt>SQLITE_WARNING</dt> 

</dl> <h3>run_time_limit_categories</h3>
<dl> 
<dt>SQLITE_LIMIT_LENGTH</dt> 
 
<dt>SQLITE_LIMIT_SQL_LENGTH</dt> 
 
<dt>SQLITE_LIMIT_COLUMN</dt> 
 
<dt>SQLITE_LIMIT_EXPR_DEPTH</dt> 
 
<dt>SQLITE_LIMIT_COMPOUND_SELECT</dt> 
 
<dt>SQLITE_LIMIT_VDBE_OP</dt> 
 
<dt>SQLITE_LIMIT_FUNCTION_ARG</dt> 
 
<dt>SQLITE_LIMIT_ATTACHED</dt> 
 
<dt>SQLITE_LIMIT_LIKE_PATTERN_LENGTH</dt> 
 
<dt>SQLITE_LIMIT_VARIABLE_NUMBER</dt> 
 
<dt>SQLITE_LIMIT_TRIGGER_DEPTH</dt> 
 
<dt>SQLITE_LIMIT_WORKER_THREADS</dt> 

</dl>
