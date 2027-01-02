---
title: "mdb_internal(3)"
name: "mdb_internal"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mdb_internal/"
description: "internal – LMDB Internals"
---

<p>internal – LMDB Internals</p> <h2>SYNOPSIS</h2>
<h3>Topics</h3><p>ID List Management Compatibility Macros Debug Macros Reader Lock Table Page Flags Node Flags Transaction DB Flags Transaction Flags Cursor Flags</p><h3>Data Structures</h3><p>struct MDB_page struct MDB_page2 struct MDB_node struct MDB_db struct MDB_meta union MDB_metabuf struct MDB_dbx struct MDB_txn Opaque structure for a transaction handle. struct MDB_cursor Opaque structure for navigating through a database. struct MDB_xcursor struct MDB_pgstate struct MDB_env Opaque structure for a database environment. struct MDB_ntxn struct MDB_name struct mdb_copy</p><h3>Macros</h3><pre><code>#define LOCK_MUTEX(rc, env, mutex)
#define mdb_mutex_failed(env, mutex, rc)
#define MDB_DSYNC O_SYNC
#define MDB_FDATASYNC fdatasync
#define MDB_MSYNC(addr, len, flags)
#define MS_SYNC 1
#define MS_ASYNC 0
#define MAX_PAGESIZE (PAGEBASE ? 0x10000 : 0x8000)
The maximum size of a database page. #define MDB_MINKEYS 2
#define MDB_MAGIC 0xBEEFC0DE
#define MDB_DATA_VERSION ((MDB_DEVEL) ? 999 : 1)
#define MDB_LOCK_VERSION 1
#define MDB_MAXKEYSIZE ((MDB_DEVEL) ? 0 : 511)
The max size of a key we can write, or 0 for computed max. #define ENV_MAXKEY(env)
#define MAXDATASIZE 0xffffffffUL
The maximum size of a data item. #define DKBUF
#define DDBUF
#define DKEY(x)
#define P_INVALID (~(pgno_t)0)
#define F_ISSET(w, f)
#define EVEN(n)
#define DEFAULT_MAPSIZE 1048576
#define MP_PGNO(p)
#define MP_PAD(p)
#define MP_FLAGS(p)
#define MP_LOWER(p)
#define MP_UPPER(p)
#define MP_PTRS(p)
#define PAGEHDRSZ ((unsigned) offsetof(MDB_page, mp_ptrs))
#define METADATA(p)
#define PAGEBASE ((MDB_DEVEL) ? PAGEHDRSZ : 0)
#define NUMKEYS(p)
#define SIZELEFT(p)
#define PAGEFILL(env, p)
#define FILL_THRESHOLD 250
#define IS_LEAF(p)
#define IS_LEAF2(p)
#define IS_BRANCH(p)
#define IS_OVERFLOW(p)
#define IS_SUBP(p)
#define OVPAGES(size, psize)
#define NEXT_LOOSE_PAGE(p)
#define NODESIZE offsetof(MDB_node, mn_data)
#define PGNO_TOPWORD ((pgno_t)-1 &gt; 0xffffffffu ? 32 : 0)
#define INDXSIZE(k)
#define LEAFSIZE(k, d)
#define NODEPTR(p, i)
#define NODEKEY(node)
#define NODEDATA(node)
#define NODEPGNO(node)
#define SETPGNO(node, pgno)
#define NODEDSZ(node)
#define SETDSZ(node, size)
#define NODEKSZ(node)
#define COPY_PGNO(dst, src)
#define LEAF2KEY(p, i, ks)
#define MDB_GET_KEY(node, keyptr)
#define MDB_GET_KEY2(node, key)
#define MDB_VALID 0x8000
#define PERSISTENT_FLAGS (0xffff &amp; ~(MDB_VALID))
#define VALID_FLAGS
#define FREE_DBI 0
#define MAIN_DBI 1
#define CORE_DBS 2
#define NUM_METAS 2
#define CURSOR_STACK 32
#define XCURSOR_INITED(mc)
#define XCURSOR_REFRESH(mc, top, mp)
#define MDB_COMMIT_PAGES 64
#define MAX_WRITE (0x40000000U &gt;&gt; (sizeof(ssize_t) == 4))
#define TXN_DBI_EXIST(txn, dbi, validity)
#define TXN_DBI_CHANGED(txn, dbi)
#define MDB_END_NAMES
#define MDB_END_OPMASK 0x0F
#define MDB_END_UPDATE 0x10
#define MDB_END_FREE 0x20
#define MDB_END_SLOT MDB_NOTLS
#define MDB_PS_MODIFY 1
#define MDB_PS_ROOTONLY 2
#define MDB_PS_FIRST 4
#define MDB_PS_LAST 8
#define MDB_SPLIT_REPLACE MDB_APPENDDUP
#define mdb_env_close0(env, excl)
#define mdb_cmp_clong mdb_cmp_cint
#define mdb_cassert(mc, expr)
#define mdb_tassert(txn, expr)
#define mdb_eassert(env, expr)
#define mdb_assert0(env, expr, expr_txt)
#define MDB_NAME(str)
#define mdb_name_cpy strcpy
#define MDB_SUFFLEN 9
#define mdb_fname_destroy(fname)
#define MDB_CLOEXEC 0
#define CHANGEABLE (MDB_NOSYNC|MDB_NOMETASYNC|MDB_MAPASYNC|MDB_NOMEMINIT)
#define CHANGELESS
#define MDB_NOSPILL 0x8000
#define WITH_CURSOR_TRACKING(mn, act)
#define MDB_WBUF (1024*1024)
#define MDB_EOF 0x10</code></pre><h3>Typedefs</h3><pre><code>typedef MDB_ID pgno_t
typedef MDB_ID txnid_t
typedef uint16_t indx_t
typedef char mdb_nchar_t</code></pre><h3>Enumerations</h3><p>enum { MDB_END_COMMITTED, MDB_END_EMPTY_COMMIT, MDB_END_ABORT, MDB_END_RESET, MDB_END_RESET_TMP, MDB_END_FAIL_BEGIN, MDB_END_FAIL_BEGINCHILD } enum Pidlock_op { Pidset = F_SETLK, Pidcheck = F_GETLK } enum mdb_fopen_type { MDB_O_RDONLY = O_RDONLY, MDB_O_RDWR = O_RDWR |O_CREAT, MDB_O_META = O_WRONLY|MDB_DSYNC |MDB_CLOEXEC, MDB_O_COPY = O_WRONLY|O_CREAT|O_EXCL|MDB_CLOEXEC, MDB_O_MASK = MDB_O_RDWR|MDB_CLOEXEC | MDB_O_RDONLY|MDB_O_META|MDB_O_COPY, MDB_O_LOCKS = MDB_O_RDWR|MDB_CLOEXEC | ((MDB_O_MASK+1) &amp; ~MDB_O_MASK) }</p><h3>Functions</h3><p>static int mdb_page_alloc (MDB_cursor *mc, int num, MDB_page **mp) static int mdb_page_new (MDB_cursor *mc, uint32_t flags, int num, MDB_page **mp) static int mdb_page_touch (MDB_cursor *mc) static void mdb_txn_end (MDB_txn *txn, unsigned mode) static int mdb_page_get (MDB_cursor *mc, pgno_t pgno, MDB_page **mp, int *lvl) static int mdb_page_search_root (MDB_cursor *mc, MDB_val *key, int modify) static int mdb_page_search (MDB_cursor *mc, MDB_val *key, int flags) static int mdb_page_merge (MDB_cursor *csrc, MDB_cursor *cdst) static int mdb_page_split (MDB_cursor *mc, MDB_val *newkey, MDB_val *newdata, pgno_t newpgno, unsigned int nflags) static int mdb_env_read_header (MDB_env *env, MDB_meta *meta) static MDB_meta * mdb_env_pick_meta (const MDB_env *env) static int mdb_env_write_meta (MDB_txn *txn) static void mdb_env_close0 (MDB_env *env, int excl) static MDB_node * mdb_node_search (MDB_cursor *mc, MDB_val *key, int *exactp) static int mdb_node_add (MDB_cursor *mc, indx_t indx, MDB_val *key, MDB_val *data, pgno_t pgno, unsigned int flags) static void mdb_node_del (MDB_cursor *mc, int ksize) static void mdb_node_shrink (MDB_page *mp, indx_t indx) static int mdb_node_move (MDB_cursor *csrc, MDB_cursor *cdst, int fromleft) static int mdb_node_read (MDB_cursor *mc, MDB_node *leaf, MDB_val *data) static size_t mdb_leaf_size (MDB_env *env, MDB_val *key, MDB_val *data) static size_t mdb_branch_size (MDB_env *env, MDB_val *key) static int mdb_rebalance (MDB_cursor *mc) static int mdb_update_key (MDB_cursor *mc, MDB_val *key) static void mdb_cursor_pop (MDB_cursor *mc) static int mdb_cursor_push (MDB_cursor *mc, MDB_page *mp) static int _mdb_cursor_del (MDB_cursor *mc, unsigned int flags) static int _mdb_cursor_put (MDB_cursor *mc, MDB_val *key, MDB_val *data, unsigned int flags) static int mdb_cursor_del0 (MDB_cursor *mc) static int mdb_del0 (MDB_txn *txn, MDB_dbi dbi, MDB_val *key, MDB_val *data, unsigned flags) static int mdb_cursor_sibling (MDB_cursor *mc, int move_right) static int mdb_cursor_next (MDB_cursor *mc, MDB_val *key, MDB_val *data, MDB_cursor_op op) static int mdb_cursor_prev (MDB_cursor *mc, MDB_val *key, MDB_val *data, MDB_cursor_op op) static int mdb_cursor_set (MDB_cursor *mc, MDB_val *key, MDB_val *data, MDB_cursor_op op, int *exactp) static int mdb_cursor_first (MDB_cursor *mc, MDB_val *key, MDB_val *data) static int mdb_cursor_last (MDB_cursor *mc, MDB_val *key, MDB_val *data) static void mdb_cursor_init (MDB_cursor *mc, MDB_txn *txn, MDB_dbi dbi, MDB_xcursor *mx) static void mdb_xcursor_init0 (MDB_cursor *mc) static void mdb_xcursor_init1 (MDB_cursor *mc, MDB_node *node) static void mdb_xcursor_init2 (MDB_cursor *mc, MDB_xcursor *src_mx, int force) static int mdb_drop0 (MDB_cursor *mc, int subs) static void mdb_default_cmp (MDB_txn *txn, MDB_dbi dbi) static int mdb_reader_check0 (MDB_env *env, int rlocked, int *dead) char *ESECT mdb_version (int *major, int *minor, int *patch) Return the LMDB library version information. char * mdb_strerror (int err) Return a string describing a given error code. static void ESECT mdb_assert_fail (MDB_env *env, const char *expr_txt, const char *func, const char *file, int line) int mdb_cmp (MDB_txn *txn, MDB_dbi dbi, const MDB_val *a, const MDB_val *b) Compare two data items according to a particular database. int mdb_dcmp (MDB_txn *txn, MDB_dbi dbi, const MDB_val *a, const MDB_val *b) Compare two data items according to a particular database. static MDB_page * mdb_page_malloc (MDB_txn *txn, unsigned num) static void mdb_page_free (MDB_env *env, MDB_page *mp) static void mdb_dpage_free (MDB_env *env, MDB_page *dp) static void mdb_dlist_free (MDB_txn *txn) static int mdb_page_loose (MDB_cursor *mc, MDB_page *mp) static int mdb_pages_xkeep (MDB_cursor *mc, unsigned pflags, int all) static int mdb_page_flush (MDB_txn *txn, int keep) static int mdb_page_spill (MDB_cursor *m0, MDB_val *key, MDB_val *data) static txnid_t mdb_find_oldest (MDB_txn *txn) static void mdb_page_dirty (MDB_txn *txn, MDB_page *mp) static void mdb_page_copy (MDB_page *dst, MDB_page *src, unsigned int psize) static int mdb_page_unspill (MDB_txn *txn, MDB_page *mp, MDB_page **ret) int mdb_env_sync (MDB_env *env, int force) Flush the data buffers to disk. static int mdb_cursor_shadow (MDB_txn *src, MDB_txn *dst) static void mdb_cursors_close (MDB_txn *txn, unsigned merge) static int mdb_reader_pid (MDB_env *env, enum Pidlock_op op, MDB_PID_T pid) static int mdb_txn_renew0 (MDB_txn *txn) int mdb_txn_renew (MDB_txn *txn) Renew a read-only transaction. int mdb_txn_begin (MDB_env *env, MDB_txn *parent, unsigned int flags, MDB_txn **ret) Create a transaction for use with the environment. MDB_env * mdb_txn_env (MDB_txn *txn) Returns the transaction's MDB_env. size_t mdb_txn_id (MDB_txn *txn) Return the transaction's ID. static void mdb_dbis_update (MDB_txn *txn, int keep) void mdb_txn_reset (MDB_txn *txn) Reset a read-only transaction. static void _mdb_txn_abort (MDB_txn *txn) void mdb_txn_abort (MDB_txn *txn) Abandon all the operations of the transaction instead of saving them. static int mdb_freelist_save (MDB_txn *txn) static int _mdb_txn_commit (MDB_txn *txn) int mdb_txn_commit (MDB_txn *txn) Commit all the operations of a transaction into the database. static void ESECT mdb_env_init_meta0 (MDB_env *env, MDB_meta *meta) static int ESECT mdb_env_init_meta (MDB_env *env, MDB_meta *meta) int ESECT mdb_env_create (MDB_env **env) Create an LMDB environment handle. static int ESECT mdb_env_map (MDB_env *env, void *addr) int ESECT mdb_env_set_mapsize (MDB_env *env, size_t size) Set the size of the memory map to use for this environment. int ESECT mdb_env_set_maxdbs (MDB_env *env, MDB_dbi dbs) Set the maximum number of named databases for the environment. int ESECT mdb_env_set_maxreaders (MDB_env *env, unsigned int readers) Set the maximum number of threads/reader slots for the environment. int ESECT mdb_env_get_maxreaders (MDB_env *env, unsigned int *readers) Get the maximum number of threads/reader slots for the environment. static int ESECT mdb_fsize (HANDLE fd, size_t *size) static int ESECT mdb_fname_init (const char *path, unsigned envflags, MDB_name *fname) static int ESECT mdb_fopen (const MDB_env *env, MDB_name *fname, enum mdb_fopen_type which, mdb_mode_t mode, HANDLE *res) static int ESECT mdb_env_open2 (MDB_env *env) static void mdb_env_reader_dest (void *ptr) static int ESECT mdb_env_share_locks (MDB_env *env, int *excl) static int ESECT mdb_env_excl_lock (MDB_env *env, int *excl) static int ESECT mdb_env_setup_locks (MDB_env *env, MDB_name *fname, int mode, int *excl) int ESECT mdb_env_open (MDB_env *env, const char *path, unsigned int flags, mdb_mode_t mode) Open an environment handle. void ESECT mdb_env_close (MDB_env *env) Close the environment and release the memory map. static int mdb_cmp_long (const MDB_val *a, const MDB_val *b) static int mdb_cmp_int (const MDB_val *a, const MDB_val *b) static int mdb_cmp_cint (const MDB_val *a, const MDB_val *b) static int mdb_cmp_memn (const MDB_val *a, const MDB_val *b) static int mdb_cmp_memnr (const MDB_val *a, const MDB_val *b) static int mdb_page_search_lowest (MDB_cursor *mc) static int mdb_ovpage_free (MDB_cursor *mc, MDB_page *mp) int mdb_get (MDB_txn *txn, MDB_dbi dbi, MDB_val *key, MDB_val *data) Get items from a database. int mdb_cursor_get (MDB_cursor *mc, MDB_val *key, MDB_val *data, MDB_cursor_op op) Retrieve by cursor. static int mdb_cursor_touch (MDB_cursor *mc) int mdb_cursor_put (MDB_cursor *mc, MDB_val *key, MDB_val *data, unsigned int flags) Store by cursor. int mdb_cursor_del (MDB_cursor *mc, unsigned int flags) Delete current key/data pair. int mdb_cursor_open (MDB_txn *txn, MDB_dbi dbi, MDB_cursor **ret) Create a cursor handle. int mdb_cursor_renew (MDB_txn *txn, MDB_cursor *mc) Renew a cursor handle. int mdb_cursor_count (MDB_cursor *mc, size_t *countp) Return count of duplicates for current key. void mdb_cursor_close (MDB_cursor *mc) Close a cursor handle. MDB_txn * mdb_cursor_txn (MDB_cursor *mc) Return the cursor's transaction handle. MDB_dbi mdb_cursor_dbi (MDB_cursor *mc) Return the cursor's database handle. static void mdb_cursor_copy (const MDB_cursor *csrc, MDB_cursor *cdst) int mdb_del (MDB_txn *txn, MDB_dbi dbi, MDB_val *key, MDB_val *data) Delete items from a database. int mdb_put (MDB_txn *txn, MDB_dbi dbi, MDB_val *key, MDB_val *data, unsigned int flags) Store items into a database. static THREAD_RET ESECT CALL_CONV mdb_env_copythr (void *arg) static int ESECT mdb_env_cthr_toggle (mdb_copy *my, int adjust) static int ESECT mdb_env_cwalk (mdb_copy *my, pgno_t *pg, int flags) static int ESECT mdb_env_copyfd1 (MDB_env *env, HANDLE fd) static int ESECT mdb_env_copyfd0 (MDB_env *env, HANDLE fd) int ESECT mdb_env_copyfd2 (MDB_env *env, HANDLE fd, unsigned int flags) int ESECT mdb_env_copyfd (MDB_env *env, HANDLE fd) int ESECT mdb_env_copy2 (MDB_env *env, const char *path, unsigned int flags) Copy an LMDB environment to the specified path, with options. int ESECT mdb_env_copy (MDB_env *env, const char *path) Copy an LMDB environment to the specified path. int ESECT mdb_env_set_flags (MDB_env *env, unsigned int flag, int onoff) Set environment flags. int ESECT mdb_env_get_flags (MDB_env *env, unsigned int *arg) Get environment flags. int ESECT mdb_env_set_userctx (MDB_env *env, void *ctx) Set application information associated with the MDB_env. void *ESECT mdb_env_get_userctx (MDB_env *env) Get the application information associated with the MDB_env. int ESECT mdb_env_set_assert (MDB_env *env, MDB_assert_func *func) int ESECT mdb_env_get_path (MDB_env *env, const char **arg) Return the path that was used in mdb_env_open(). int ESECT mdb_env_get_fd (MDB_env *env, mdb_filehandle_t *arg) Return the filedescriptor for the given environment. static int ESECT mdb_stat0 (MDB_env *env, MDB_db *db, MDB_stat *arg) int ESECT mdb_env_stat (MDB_env *env, MDB_stat *arg) Return statistics about the LMDB environment. int ESECT mdb_env_info (MDB_env *env, MDB_envinfo *arg) Return information about the LMDB environment. int mdb_dbi_open (MDB_txn *txn, const char *name, unsigned int flags, MDB_dbi *dbi) Open a database in the environment. int ESECT mdb_stat (MDB_txn *txn, MDB_dbi dbi, MDB_stat *arg) Retrieve statistics for a database. void mdb_dbi_close (MDB_env *env, MDB_dbi dbi) Close a database handle. Normally unnecessary. Use with care: int mdb_dbi_flags (MDB_txn *txn, MDB_dbi dbi, unsigned int *flags) Retrieve the DB flags for a database handle. int mdb_drop (MDB_txn *txn, MDB_dbi dbi, int del) Empty or delete+close a database. int mdb_set_compare (MDB_txn *txn, MDB_dbi dbi, MDB_cmp_func *cmp) Set a custom key comparison function for a database. int mdb_set_dupsort (MDB_txn *txn, MDB_dbi dbi, MDB_cmp_func *cmp) Set a custom data comparison function for a MDB_DUPSORT database. int mdb_set_relfunc (MDB_txn *txn, MDB_dbi dbi, MDB_rel_func *rel) Set a relocation function for a MDB_FIXEDMAP database. int mdb_set_relctx (MDB_txn *txn, MDB_dbi dbi, void *ctx) Set a context pointer for a MDB_FIXEDMAP database's relocation function. int ESECT mdb_env_get_maxkeysize (MDB_env *env) Get the maximum size of keys and MDB_DUPSORT data we can write. int ESECT mdb_reader_list (MDB_env *env, MDB_msg_func *func, void *ctx) Dump the entries in the reader lock table. static int ESECT mdb_pid_insert (MDB_PID_T *ids, MDB_PID_T pid) int ESECT mdb_reader_check (MDB_env *env, int *dead) Check for stale entries in the reader lock table.</p><h3>Variables</h3><p>static char *const mdb_errstr [] static const mdb_nchar_t *const mdb_suffixes [2][2]</p>  <h2>struct MDB_page</h2>
<p>Common header for all page types. The page type depends on <b>mp_flags</b>.</p>

<p><b>P_BRANCH</b> and <b>P_LEAF</b> pages have unsorted '<b>MDB_node</b>'s at the end, with sorted <b>mp_ptrs</b>[] entries referring to them. Exception: <b>P_LEAF2</b> pages omit mp_ptrs and pack sorted <b>MDB_DUPFIXED</b> values after the page header.</p>

<p><b>P_OVERFLOW</b> records occupy one or more contiguous pages where only the first has a page header. They hold the real data of <b>F_BIGDATA</b> nodes.</p>

<p><b>P_SUBP</b> sub-pages are small leaf &quot;pages&quot; with duplicate data. A node with flag <b>F_DUPDATA</b> but not <b>F_SUBDATA</b> contains a sub-page. (Duplicate data can also go in sub-databases, which use normal pages.)</p>

<p><b>P_META</b> pages contain <b>MDB_meta</b>, the start point of an LMDB snapshot.</p>

<p>Each non-metapage up to <b>MDB_meta</b>.mm_last_pg is reachable exactly once in the snapshot: Either used by a database or listed in a freeDB record.</p>
<p> <br/> <b>Data Fields</b> <br/>
</p>
<p> <br/> union { <br/> <b>pgno_t</b> <b>p_pgno</b> <br/> struct <b>MDB_page</b> * <b>p_next</b> <br/> } <b>mp_p</b> <br/> uint16_t <b>mp_pad</b> <br/> uint16_t <b>mp_flags</b> <br/> union { <br/> struct { <br/> <b>indx_t</b> <b>pb_lower</b> <br/> <b>indx_t</b> <b>pb_upper</b> <br/> } <b>pb</b> <br/> uint32_t <b>pb_pages</b> <br/> } <b>mp_pb</b> <br/> <b>indx_t</b> <b>mp_ptrs</b> [0] <br/> <br/>
</p> <h2>Field Documentation</h2> <h3><b>pgno_t</b> MDB_page::p_pgno</h3>
<p>page number</p> <h3>struct <b>MDB_page</b>* MDB_page::p_next</h3>
<p>for in-memory list of freed pages</p> <h3>uint16_t MDB_page::mp_pad</h3>
<p>key size if this is a LEAF2 page</p> <h3>uint16_t MDB_page::mp_flags</h3>
<p><b>Page Flags</b></p> <h3><b>indx_t</b> MDB_page::pb_lower</h3>
<p>lower bound of free space</p> <h3><b>indx_t</b> MDB_page::pb_upper</h3>
<p>upper bound of free space</p> <h3>uint32_t MDB_page::pb_pages</h3>
<p>number of overflow pages</p> <h3><b>indx_t</b> MDB_page::mp_ptrs[0]</h3>
<p>dynamic size</p> <h2>struct MDB_page2</h2>
<p>Alternate page header, for 2-byte aligned access</p>
<p> <br/> <b>Data Fields</b> <br/>
</p>
<p> <br/> uint16_t <b>mp2_p</b> [sizeof(<b>pgno_t</b>)/2] <br/> uint16_t <b>mp2_pad</b> <br/> uint16_t <b>mp2_flags</b> <br/> <b>indx_t</b> <b>mp2_lower</b> <br/> <b>indx_t</b> <b>mp2_upper</b> <br/> <b>indx_t</b> <b>mp2_ptrs</b> [0] <br/> <br/>
</p> <h2>struct MDB_node</h2>
<p>Header for a single key/data pair within a page. Used in pages of type <b>P_BRANCH</b> and <b>P_LEAF</b> without <b>P_LEAF2</b>. We guarantee 2-byte alignment for '<b>MDB_node</b>'s.</p>

<p><b>mn_lo</b> and <b>mn_hi</b> are used for data size on leaf nodes, and for child pgno on branch nodes. On 64 bit platforms, <b>mn_flags</b> is also used for pgno. (Branch nodes have no flags). Lo and hi are in host byte order in case some accesses can be optimized to 32-bit word access.</p>

<p>Leaf node flags describe node contents. <b>F_BIGDATA</b> says the node's data part is the page number of an overflow page with actual data. <b>F_DUPDATA</b> and <b>F_SUBDATA</b> can be combined giving duplicate data in a sub-page/sub-database, and named databases (just <b>F_SUBDATA</b>).</p>
<p> <br/> <b>Data Fields</b> <br/>
</p>
<p> <br/> unsigned short <b>mn_flags</b> <br/> unsigned short <b>mn_ksize</b> <br/> char <b>mn_data</b> [1] <br/> <br/>
</p>
<p><b></b></p>
<p> <br/> <br/> unsigned short <b>mn_lo</b> <br/> unsigned short <b>mn_hi</b> <br/> <br/> <br/>
</p> <h2>Field Documentation</h2> <h3>unsigned short MDB_node::mn_lo</h3>
<p>part of data size or pgno</p> <h3>unsigned short MDB_node::mn_hi</h3>
<p>part of data size or pgno</p> <h3>unsigned short MDB_node::mn_flags</h3>
<p><b>Node Flags</b></p> <h3>unsigned short MDB_node::mn_ksize</h3>
<p>key size</p> <h3>char MDB_node::mn_data[1]</h3>
<p>key and data are appended here</p> <h2>struct MDB_db</h2>
<p>Information about a single database in the environment.</p>
<p> <br/> <b>Data Fields</b> <br/>
</p>
<p> <br/> uint32_t <b>md_pad</b> <br/> uint16_t <b>md_flags</b> <br/> uint16_t <b>md_depth</b> <br/> <b>pgno_t</b> <b>md_branch_pages</b> <br/> <b>pgno_t</b> <b>md_leaf_pages</b> <br/> <b>pgno_t</b> <b>md_overflow_pages</b> <br/> size_t <b>md_entries</b> <br/> <b>pgno_t</b> <b>md_root</b> <br/> <br/>
</p> <h2>Field Documentation</h2> <h3>uint32_t MDB_db::md_pad</h3>
<p>also ksize for LEAF2 pages</p> <h3>uint16_t MDB_db::md_flags</h3>
<p><b>Database Flags</b></p> <h3>uint16_t MDB_db::md_depth</h3>
<p>depth of this tree</p> <h3><b>pgno_t</b> MDB_db::md_branch_pages</h3>
<p>number of internal pages</p> <h3><b>pgno_t</b> MDB_db::md_leaf_pages</h3>
<p>number of leaf pages</p> <h3><b>pgno_t</b> MDB_db::md_overflow_pages</h3>
<p>number of overflow pages</p> <h3>size_t MDB_db::md_entries</h3>
<p>number of data items</p> <h3><b>pgno_t</b> MDB_db::md_root</h3>
<p>the root page of this tree</p> <h2>struct MDB_meta</h2>
<p>Meta page content. A meta page is the start point for accessing a database snapshot. Pages 0-1 are meta pages. Transaction N writes meta page #(N % 2).</p>
<p> <br/> <b>Data Fields</b> <br/>
</p>
<p> <br/> uint32_t <b>mm_magic</b> <br/> uint32_t <b>mm_version</b> <br/> void * <b>mm_address</b> <br/> size_t <b>mm_mapsize</b> <br/> <b>MDB_db</b> <b>mm_dbs</b> [<b>CORE_DBS</b>] <br/> <b>pgno_t</b> <b>mm_last_pg</b> <br/> volatile <b>txnid_t</b> <b>mm_txnid</b> <br/> <br/>
</p> <h2>Field Documentation</h2> <h3>uint32_t MDB_meta::mm_magic</h3>
<p>Stamp identifying this as an LMDB file. It must be set to <b>MDB_MAGIC</b>.</p> <h3>uint32_t MDB_meta::mm_version</h3>
<p>Version number of this file. Must be set to <b>MDB_DATA_VERSION</b>.</p> <h3>void* MDB_meta::mm_address</h3>
<p>address for fixed mapping</p> <h3>size_t MDB_meta::mm_mapsize</h3>
<p>size of mmap region</p> <h3><b>MDB_db</b> MDB_meta::mm_dbs[<b>CORE_DBS</b>]</h3>
<p>first is free space, 2nd is main db</p> <h3><b>pgno_t</b> MDB_meta::mm_last_pg</h3>
<p>Last used page in the datafile. Actually the file may be shorter if the freeDB lists the final pages.</p> <h3>volatile <b>txnid_t</b> MDB_meta::mm_txnid</h3>
<p>txnid that committed this page</p> <h2>union MDB_metabuf</h2>
<p>Buffer for a stack-allocated meta page. The members define size and alignment, and silence type aliasing warnings. They are not used directly; that could mean incorrectly using several union members in parallel.</p>
<p> <br/> <b>Data Fields</b> <br/>
</p>
<p> <br/> <b>MDB_page</b> <b>mb_page</b> <br/> struct { <br/> char <b>mm_pad</b> [<b>PAGEHDRSZ</b>] <br/> <b>MDB_meta</b> <b>mm_meta</b> <br/> } <b>mb_metabuf</b> <br/> <br/>
</p> <h2>struct MDB_dbx</h2>
<p>Auxiliary DB info. The information here is mostly static/read-only. There is only a single copy of this record in the environment.</p>
<p> <br/> <b>Data Fields</b> <br/>
</p>
<p> <br/> <b>MDB_val</b> <b>md_name</b> <br/> <b>MDB_cmp_func</b> * <b>md_cmp</b> <br/> <b>MDB_cmp_func</b> * <b>md_dcmp</b> <br/> <b>MDB_rel_func</b> * <b>md_rel</b> <br/> void * <b>md_relctx</b> <br/> <br/>
</p> <h2>Field Documentation</h2> <h3><b>MDB_val</b> MDB_dbx::md_name</h3>
<p>name of the database</p> <h3><b>MDB_cmp_func</b>* MDB_dbx::md_cmp</h3>
<p>function for comparing keys</p> <h3><b>MDB_cmp_func</b>* MDB_dbx::md_dcmp</h3>
<p>function for comparing data items</p> <h3><b>MDB_rel_func</b>* MDB_dbx::md_rel</h3>
<p>user relocate function</p> <h3>void* MDB_dbx::md_relctx</h3>
<p>user-provided context for md_rel</p> <h2>struct MDB_txn</h2>
<p>Opaque structure for a transaction handle.</p>
<p>A database transaction. Every operation requires a transaction handle.</p>

<p>All database operations require a transaction handle. Transactions may be read-only or read-write.</p>
<p> <br/> <b>Data Fields</b> <br/>
</p>
<p> <br/> <b>MDB_txn</b> * <b>mt_parent</b> <br/> <b>MDB_txn</b> * <b>mt_child</b> <br/> <b>pgno_t</b> <b>mt_next_pgno</b> <br/> <b>txnid_t</b> <b>mt_txnid</b> <br/> <b>MDB_env</b> * <b>mt_env</b> <br/> <b>MDB_IDL</b> <b>mt_free_pgs</b> <br/> <b>MDB_page</b> * <b>mt_loose_pgs</b> <br/> int <b>mt_loose_count</b> <br/> <b>MDB_IDL</b> <b>mt_spill_pgs</b> <br/> union { <br/> <b>MDB_ID2L</b> <b>dirty_list</b> <br/> <b>MDB_reader</b> * <b>reader</b> <br/> } <b>mt_u</b> <br/> <b>MDB_dbx</b> * <b>mt_dbxs</b> <br/> <b>MDB_db</b> * <b>mt_dbs</b> <br/> unsigned int * <b>mt_dbiseqs</b> <br/> <b>MDB_cursor</b> ** <b>mt_cursors</b> <br/> unsigned char * <b>mt_dbflags</b> <br/> <b>MDB_dbi</b> <b>mt_numdbs</b> <br/> unsigned int <b>mt_flags</b> <br/> unsigned int <b>mt_dirty_room</b> <br/> <br/>
</p> <h2>Field Documentation</h2> <h3><b>MDB_txn</b>* MDB_txn::mt_parent</h3>
<p>parent of a nested txn</p> <h3><b>MDB_txn</b>* MDB_txn::mt_child</h3>
<p>Nested txn under this txn, set together with flag <b>MDB_TXN_HAS_CHILD</b></p> <h3><b>pgno_t</b> MDB_txn::mt_next_pgno</h3>
<p>next unallocated page</p> <h3><b>txnid_t</b> MDB_txn::mt_txnid</h3>
<p>The ID of this transaction. IDs are integers incrementing from 1. Only committed write transactions increment the ID. If a transaction aborts, the ID may be re-used by the next writer.</p> <h3><b>MDB_env</b>* MDB_txn::mt_env</h3>
<p>the DB environment</p> <h3><b>MDB_IDL</b> MDB_txn::mt_free_pgs</h3>
<p>The list of pages that became unused during this transaction.</p> <h3><b>MDB_page</b>* MDB_txn::mt_loose_pgs</h3>
<p>The list of loose pages that became unused and may be reused in this transaction, linked through <b>NEXT_LOOSE_PAGE(page)</b>.</p> <h3>int MDB_txn::mt_loose_count</h3>
<p>Number of loose pages (<b>mt_loose_pgs</b>)</p> <h3><b>MDB_IDL</b> MDB_txn::mt_spill_pgs</h3>
<p>The sorted list of dirty pages we temporarily wrote to disk because the dirty list was full. page numbers in here are shifted left by 1, deleted slots have the LSB set.</p> <h3><b>MDB_ID2L</b> MDB_txn::dirty_list</h3>
<p>For write txns: Modified pages. Sorted when not MDB_WRITEMAP.</p> <h3><b>MDB_reader</b>* MDB_txn::reader</h3>
<p>For read txns: This thread/txn's reader table slot, or NULL.</p> <h3><b>MDB_dbx</b>* MDB_txn::mt_dbxs</h3>
<p>Array of records for each DB known in the environment.</p> <h3><b>MDB_db</b>* MDB_txn::mt_dbs</h3>
<p>Array of <b>MDB_db</b> records for each known DB</p> <h3>unsigned int* MDB_txn::mt_dbiseqs</h3>
<p>Array of sequence numbers for each DB handle</p> <h3><b>MDB_cursor</b>** MDB_txn::mt_cursors</h3>
<p>In write txns, array of cursors for each DB</p> <h3>unsigned char* MDB_txn::mt_dbflags</h3>
<p>Array of flags for each DB</p> <h3><b>MDB_dbi</b> MDB_txn::mt_numdbs</h3>
<p>Number of DB records in use, or 0 when the txn is finished. This number only ever increments until the txn finishes; we don't decrement it when individual DB handles are closed.</p> <h3>unsigned int MDB_txn::mt_flags</h3>
<p><b>Transaction Flags</b></p> <h3>unsigned int MDB_txn::mt_dirty_room</h3>
<p><b>dirty_list</b> room: Array size - #dirty pages visible to this txn. Includes ancestor txns' dirty pages not hidden by other txns' dirty/spilled pages. Thus commit(nested txn) has room to merge dirty_list into mt_parent after freeing hidden mt_parent pages.</p> <h2>struct MDB_cursor</h2>
<p>Opaque structure for navigating through a database.</p>
<p>Cursors are used for all DB operations. A cursor holds a path of (page pointer, key index) from the DB root to a position in the DB, plus other state. <b>MDB_DUPSORT</b> cursors include an xcursor to the current data item. Write txns track their cursors and keep them up to date when data moves. Exception: An xcursor's pointer to a <b>P_SUBP</b> page can be stale. (A node with <b>F_DUPDATA</b> but no <b>F_SUBDATA</b> contains a subpage).</p>
<p> <br/> <b>Data Fields</b> <br/>
</p>
<p> <br/> <b>MDB_cursor</b> * <b>mc_next</b> <br/> <b>MDB_cursor</b> * <b>mc_backup</b> <br/> struct <b>MDB_xcursor</b> * <b>mc_xcursor</b> <br/> <b>MDB_txn</b> * <b>mc_txn</b> <br/> <b>MDB_dbi</b> <b>mc_dbi</b> <br/> <b>MDB_db</b> * <b>mc_db</b> <br/> <b>MDB_dbx</b> * <b>mc_dbx</b> <br/> unsigned char * <b>mc_dbflag</b> <br/> unsigned short <b>mc_snum</b> <br/> unsigned short <b>mc_top</b> <br/> unsigned int <b>mc_flags</b> <br/> <b>MDB_page</b> * <b>mc_pg</b> [<b>CURSOR_STACK</b>] <br/> <b>indx_t</b> <b>mc_ki</b> [<b>CURSOR_STACK</b>] <br/> <br/>
</p> <h2>Field Documentation</h2> <h3><b>MDB_cursor</b>* MDB_cursor::mc_next</h3>
<p>Next cursor on this DB in this txn</p> <h3><b>MDB_cursor</b>* MDB_cursor::mc_backup</h3>
<p>Backup of the original cursor if this cursor is a shadow</p> <h3>struct <b>MDB_xcursor</b>* MDB_cursor::mc_xcursor</h3>
<p>Context used for databases with <b>MDB_DUPSORT</b>, otherwise NULL</p> <h3><b>MDB_txn</b>* MDB_cursor::mc_txn</h3>
<p>The transaction that owns this cursor</p> <h3><b>MDB_dbi</b> MDB_cursor::mc_dbi</h3>
<p>The database handle this cursor operates on</p> <h3><b>MDB_db</b>* MDB_cursor::mc_db</h3>
<p>The database record for this cursor</p> <h3><b>MDB_dbx</b>* MDB_cursor::mc_dbx</h3>
<p>The database auxiliary record for this cursor</p> <h3>unsigned char* MDB_cursor::mc_dbflag</h3>
<p>The <b>Transaction DB Flags</b> for this database</p> <h3>unsigned short MDB_cursor::mc_snum</h3>
<p>number of pushed pages</p> <h3>unsigned short MDB_cursor::mc_top</h3>
<p>index of top page, normally mc_snum-1</p> <h3>unsigned int MDB_cursor::mc_flags</h3>
<p><b>Cursor Flags</b></p> <h3><b>MDB_page</b>* MDB_cursor::mc_pg[<b>CURSOR_STACK</b>]</h3>
<p>stack of pushed pages</p> <h3><b>indx_t</b> MDB_cursor::mc_ki[<b>CURSOR_STACK</b>]</h3>
<p>stack of page indices</p> <h2>struct MDB_xcursor</h2>
<p>Context for sorted-dup records. We could have gone to a fully recursive design, with arbitrarily deep nesting of sub-databases. But for now we only handle these levels - main DB, optional sub-DB, sorted-duplicate DB.</p>
<p> <br/> <b>Data Fields</b> <br/>
</p>
<p> <br/> <b>MDB_cursor</b> <b>mx_cursor</b> <br/> <b>MDB_db</b> <b>mx_db</b> <br/> <b>MDB_dbx</b> <b>mx_dbx</b> <br/> unsigned char <b>mx_dbflag</b> <br/> <br/>
</p> <h2>Field Documentation</h2> <h3><b>MDB_cursor</b> MDB_xcursor::mx_cursor</h3>
<p>A sub-cursor for traversing the Dup DB</p> <h3><b>MDB_db</b> MDB_xcursor::mx_db</h3>
<p>The database record for this Dup DB</p> <h3><b>MDB_dbx</b> MDB_xcursor::mx_dbx</h3>
<p>The auxiliary DB record for this Dup DB</p> <h3>unsigned char MDB_xcursor::mx_dbflag</h3>
<p>The <b>Transaction DB Flags</b> for this Dup DB</p> <h2>struct MDB_pgstate</h2>
<p>State of FreeDB old pages, stored in the <b>MDB_env</b></p>
<p> <br/> <b>Data Fields</b> <br/>
</p>
<p> <br/> <b>pgno_t</b> * <b>mf_pghead</b> <br/> <b>txnid_t</b> <b>mf_pglast</b> <br/> <br/>
</p> <h2>Field Documentation</h2> <h3><b>pgno_t</b>* MDB_pgstate::mf_pghead</h3>
<p>Reclaimed freeDB pages, or NULL before use</p> <h3><b>txnid_t</b> MDB_pgstate::mf_pglast</h3>
<p>ID of last used record, or 0 if !mf_pghead</p> <h2>struct MDB_env</h2>
<p>Opaque structure for a database environment.</p>
<p>The database environment.</p>

<p>A DB environment supports multiple databases, all residing in the same shared-memory map.</p>
<p> <br/> <b>Data Fields</b> <br/>
</p>
<p> <br/> <b>HANDLE</b> <b>me_fd</b> <br/> <b>HANDLE</b> <b>me_lfd</b> <br/> <b>HANDLE</b> <b>me_mfd</b> <br/> uint32_t <b>me_flags</b> <br/> unsigned int <b>me_psize</b> <br/> unsigned int <b>me_os_psize</b> <br/> unsigned int <b>me_maxreaders</b> <br/> volatile int <b>me_close_readers</b> <br/> <b>MDB_dbi</b> <b>me_numdbs</b> <br/> <b>MDB_dbi</b> <b>me_maxdbs</b> <br/> MDB_PID_T <b>me_pid</b> <br/> char * <b>me_path</b> <br/> char * <b>me_map</b> <br/> <b>MDB_txninfo</b> * <b>me_txns</b> <br/> <b>MDB_meta</b> * <b>me_metas</b> [<b>NUM_METAS</b>] <br/> void * <b>me_pbuf</b> <br/> <b>MDB_txn</b> * <b>me_txn</b> <br/> <b>MDB_txn</b> * <b>me_txn0</b> <br/> size_t <b>me_mapsize</b> <br/> off_t <b>me_size</b> <br/> <b>pgno_t</b> <b>me_maxpg</b> <br/> <b>MDB_dbx</b> * <b>me_dbxs</b> <br/> uint16_t * <b>me_dbflags</b> <br/> unsigned int * <b>me_dbiseqs</b> <br/> pthread_key_t <b>me_txkey</b> <br/> <b>txnid_t</b> <b>me_pgoldest</b> <br/> <b>MDB_pgstate</b> <b>me_pgstate</b> <br/> <b>MDB_page</b> * <b>me_dpages</b> <br/> <b>MDB_IDL</b> <b>me_free_pgs</b> <br/> <b>MDB_ID2L</b> <b>me_dirty_list</b> <br/> int <b>me_maxfree_1pg</b> <br/> unsigned int <b>me_nodemax</b> <br/> int <b>me_live_reader</b> <br/> void * <b>me_userctx</b> <br/> <b>MDB_assert_func</b> * <b>me_assert_func</b> <br/> <br/>
</p> <h2>Field Documentation</h2> <h3><b>HANDLE</b> MDB_env::me_fd</h3>
<p>The main data file</p> <h3><b>HANDLE</b> MDB_env::me_lfd</h3>
<p>The lock file</p> <h3><b>HANDLE</b> MDB_env::me_mfd</h3>
<p>For writing and syncing the meta pages</p> <h3>uint32_t MDB_env::me_flags</h3>
<p><b>Environment Flags</b></p> <h3>unsigned int MDB_env::me_psize</h3>
<p>DB page size, inited from me_os_psize</p> <h3>unsigned int MDB_env::me_os_psize</h3>
<p>OS page size, from <b>GET_PAGESIZE</b></p> <h3>unsigned int MDB_env::me_maxreaders</h3>
<p>size of the reader table</p> <h3>volatile int MDB_env::me_close_readers</h3>
<p>Max <b>MDB_txninfo</b>.mti_numreaders of interest to <b>mdb_env_close()</b></p> <h3><b>MDB_dbi</b> MDB_env::me_numdbs</h3>
<p>number of DBs opened</p> <h3><b>MDB_dbi</b> MDB_env::me_maxdbs</h3>
<p>size of the DB table</p> <h3>MDB_PID_T MDB_env::me_pid</h3>
<p>process ID of this env</p> <h3>char* MDB_env::me_path</h3>
<p>path to the DB files</p> <h3>char* MDB_env::me_map</h3>
<p>the memory map of the data file</p> <h3><b>MDB_txninfo</b>* MDB_env::me_txns</h3>
<p>the memory map of the lock file or NULL</p> <h3><b>MDB_meta</b>* MDB_env::me_metas[<b>NUM_METAS</b>]</h3>
<p>pointers to the two meta pages</p> <h3>void* MDB_env::me_pbuf</h3>
<p>scratch area for DUPSORT put()</p> <h3><b>MDB_txn</b>* MDB_env::me_txn</h3>
<p>current write transaction</p> <h3><b>MDB_txn</b>* MDB_env::me_txn0</h3>
<p>prealloc'd write transaction</p> <h3>size_t MDB_env::me_mapsize</h3>
<p>size of the data memory map</p> <h3>off_t MDB_env::me_size</h3>
<p>current file size</p> <h3><b>pgno_t</b> MDB_env::me_maxpg</h3>
<p>me_mapsize / me_psize</p> <h3><b>MDB_dbx</b>* MDB_env::me_dbxs</h3>
<p>array of static DB info</p> <h3>uint16_t* MDB_env::me_dbflags</h3>
<p>array of flags from <b>MDB_db.md_flags</b></p> <h3>unsigned int* MDB_env::me_dbiseqs</h3>
<p>array of dbi sequence numbers</p> <h3>pthread_key_t MDB_env::me_txkey</h3>
<p>thread-key for readers</p> <h3><b>txnid_t</b> MDB_env::me_pgoldest</h3>
<p>ID of oldest reader last time we looked</p> <h3><b>MDB_pgstate</b> MDB_env::me_pgstate</h3>
<p>state of old pages from freeDB</p> <h3><b>MDB_page</b>* MDB_env::me_dpages</h3>
<p>list of malloc'd blocks for re-use</p> <h3><b>MDB_IDL</b> MDB_env::me_free_pgs</h3>
<p>IDL of pages that became unused in a write txn</p> <h3><b>MDB_ID2L</b> MDB_env::me_dirty_list</h3>
<p>ID2L of pages written during a write txn. Length MDB_IDL_UM_SIZE.</p> <h3>int MDB_env::me_maxfree_1pg</h3>
<p>Max number of freelist items that can fit in a single overflow page</p> <h3>unsigned int MDB_env::me_nodemax</h3>
<p>Max size of a node on a page</p> <h3>int MDB_env::me_live_reader</h3>
<p>have liveness lock in reader table</p> <h3>void* MDB_env::me_userctx</h3>
<p>User-settable context</p> <h3><b>MDB_assert_func</b>* MDB_env::me_assert_func</h3>
<p>Callback for assertion failures</p> <h2>struct MDB_ntxn</h2>
<p>Nested transaction</p>
<p> <br/> <b>Data Fields</b> <br/>
</p>
<p> <br/> <b>MDB_txn</b> <b>mnt_txn</b> <br/> <b>MDB_pgstate</b> <b>mnt_pgstate</b> <br/> <br/>
</p> <h2>Field Documentation</h2> <h3><b>MDB_txn</b> MDB_ntxn::mnt_txn</h3>
<p>the transaction</p> <h3><b>MDB_pgstate</b> MDB_ntxn::mnt_pgstate</h3>
<p>parent transaction's saved freestate</p> <h2>struct MDB_name</h2>
<p>Filename - string of <b>mdb_nchar_t</b>[]</p>
<p> <br/> <b>Data Fields</b> <br/>
</p>
<p> <br/> int <b>mn_len</b> <br/> int <b>mn_alloced</b> <br/> <b>mdb_nchar_t</b> * <b>mn_val</b> <br/> <br/>
</p> <h2>Field Documentation</h2> <h3>int MDB_name::mn_len</h3>
<p>Length</p> <h3>int MDB_name::mn_alloced</h3>
<p>True if <b>mn_val</b> was malloced</p> <h3><b>mdb_nchar_t</b>* MDB_name::mn_val</h3>
<p>Contents</p> <h2>struct mdb_copy</h2>
<p>State needed for a double-buffering compacting copy.</p>
<p> <br/> <b>Data Fields</b> <br/>
</p>
<p> <br/> <b>MDB_env</b> * <b>mc_env</b> <br/> <b>MDB_txn</b> * <b>mc_txn</b> <br/> pthread_mutex_t <b>mc_mutex</b> <br/> pthread_cond_t <b>mc_cond</b> <br/> char * <b>mc_wbuf</b> [2] <br/> char * <b>mc_over</b> [2] <br/> size_t <b>mc_wlen</b> [2] <br/> size_t <b>mc_olen</b> [2] <br/> <b>pgno_t</b> <b>mc_next_pgno</b> <br/> <b>HANDLE</b> <b>mc_fd</b> <br/> int <b>mc_toggle</b> <br/> int <b>mc_new</b> <br/> volatile int <b>mc_error</b> <br/> <br/>
</p> <h2>Field Documentation</h2> <h3>pthread_cond_t mdb_copy::mc_cond</h3>
<p>Condition variable for <b>mc_new</b></p> <h3>int mdb_copy::mc_toggle</h3>
<p>Buffer number in provider</p> <h3>int mdb_copy::mc_new</h3>
<p>(0-2 buffers to write) | (<b>MDB_EOF</b> at end)</p> <h3>volatile int mdb_copy::mc_error</h3>
<p>Error code. Never cleared if set. Both threads can set nonzero to fail the copy. Not mutex-protected, LMDB expects atomic int.</p> <h2>Macro Definition Documentation</h2> <h3>#define LOCK_MUTEX( rc, env, mutex)</h3>
<p><b>Value:</b></p>
<pre>((rc) = LOCK_MUTEX0(mutex))</pre>

 <h3>#define mdb_mutex_failed( env, mutex, rc)</h3>
<p><b>Value:</b></p>
<pre>(rc)</pre>

 <h3>#define MDB_DSYNC O_SYNC</h3>
<p>A flag for opening a file and requesting synchronous data writes. This is only used when writing a meta page. It's not strictly needed; we could just do a normal write and then immediately perform a flush. But if this flag is available it saves us an extra system call.</p>

<p><b>Note</b></p>
<p>If O_DSYNC is undefined but exists in /usr/include, preferably set some compiler flag to get the definition.</p> <h3>#define MDB_FDATASYNC fdatasync</h3>
<p>Function for flushing the data of a file. Define this to fsync if fdatasync() is not supported.</p> <h3>#define MDB_MSYNC( addr, len, flags)</h3>
<p><b>Value:</b></p>
<pre>msync(addr,len,flags)</pre>

 <h3>#define MAX_PAGESIZE (<b>PAGEBASE</b> ? 0x10000 : 0x8000)</h3>
<p>The maximum size of a database page. It is 32k or 64k, since value-PAGEBASE must fit in <b>MDB_page</b>.mp_upper.</p>

<p>LMDB will use database pages &lt; OS pages if needed. That causes more I/O in write transactions: The OS must know (read) the whole page before writing a partial page.</p>

<p>Note that we don't currently support Huge pages. On Linux, regular data files cannot use Huge pages, and in general Huge pages aren't actually pageable. We rely on the OS demand-pager to read our data and page it out when memory pressure from other processes is high. So until OSs have actual paging support for Huge pages, they're not viable.</p> <h3>#define MDB_MINKEYS 2</h3>
<p>The minimum number of keys required in a database page. Setting this to a larger value will place a smaller bound on the maximum size of a data item. Data items larger than this size will be pushed into overflow pages instead of being stored directly in the B-tree node. This value used to default to 4. With a page size of 4096 bytes that meant that any item larger than 1024 bytes would go into an overflow page. That also meant that on average 2-3KB of each overflow page was wasted space. The value cannot be lower than 2 because then there would no longer be a tree structure. With this value, items larger than 2KB will go into overflow pages, and on average only 1KB will be wasted.</p> <h3>#define MDB_MAGIC 0xBEEFC0DE</h3>
<p>A stamp that identifies a file as an LMDB file. There's nothing special about this value other than that it is easily recognizable, and it will reflect any byte order mismatches.</p> <h3>#define MDB_DATA_VERSION ((<b>MDB_DEVEL</b>) ? 999 : 1)</h3>
<p>The version number for a database's datafile format.</p> <h3>#define MDB_LOCK_VERSION 1</h3>
<p>The version number for a database's lockfile format.</p> <h3>#define MDB_MAXKEYSIZE ((<b>MDB_DEVEL</b>) ? 0 : 511)</h3>
<p>The max size of a key we can write, or 0 for computed max. This macro should normally be left alone or set to 0. Note that a database with big keys or dupsort data cannot be reliably modified by a liblmdb which uses a smaller max. The default is 511 for backwards compat, or 0 when <b>MDB_DEVEL</b>.</p>

<p>Other values are allowed, for backwards compat. However: A value bigger than the computed max can break if you do not know what you are doing, and liblmdb &lt;= 0.9.10 can break when modifying a DB with keys/dupsort data bigger than its max.</p>

<p>Data items in an <b>MDB_DUPSORT</b> database are also limited to this size, since they're actually keys of a sub-DB. Keys and <b>MDB_DUPSORT</b> data items must fit on a node in a regular page.</p> <h3>#define ENV_MAXKEY( env)</h3>
<p><b>Value:</b></p>
<pre>(MDB_MAXKEYSIZE)</pre>

<p>The maximum size of a key we can write to the environment.</p> <h3>#define MAXDATASIZE 0xffffffffUL</h3>
<p>The maximum size of a data item. We only store a 32 bit value for node sizes.</p> <h3>#define DKEY( x)</h3>
<p><b>Value:</b></p>
<pre>0</pre>

 <h3>#define P_INVALID (~(<b>pgno_t</b>)0)</h3>
<p>An invalid page number. Mainly used to denote an empty tree.</p> <h3>#define F_ISSET( w, f)</h3>
<p><b>Value:</b></p>
<pre>(((w) &amp; (f)) == (f))</pre>

<p>Test if the flags <b>f</b> are set in a flag word <b>w</b>.</p> <h3>#define EVEN( n)</h3>
<p><b>Value:</b></p>
<pre>(((n) + 1U) &amp; -2) /* sign-extending -2 to match n+1U */</pre>

<p>Round <b>n</b> up to an even number.</p> <h3>#define DEFAULT_MAPSIZE 1048576</h3>
<p>Default size of memory map. This is certainly too small for any actual applications. Apps should always set the size explicitly using <b>mdb_env_set_mapsize()</b>.</p> <h3>#define MP_PGNO( p)</h3>
<p><b>Value:</b></p>
<pre>(((MDB_page2 *)(void *)(p))-&gt;mp2_p)</pre>

 <h3>#define MP_PAD( p)</h3>
<p><b>Value:</b></p>
<pre>(((MDB_page2 *)(void *)(p))-&gt;mp2_pad)</pre>

 <h3>#define MP_FLAGS( p)</h3>
<p><b>Value:</b></p>
<pre>(((MDB_page2 *)(void *)(p))-&gt;mp2_flags)</pre>

 <h3>#define MP_LOWER( p)</h3>
<p><b>Value:</b></p>
<pre>(((MDB_page2 *)(void *)(p))-&gt;mp2_lower)</pre>

 <h3>#define MP_UPPER( p)</h3>
<p><b>Value:</b></p>
<pre>(((MDB_page2 *)(void *)(p))-&gt;mp2_upper)</pre>

 <h3>#define MP_PTRS( p)</h3>
<p><b>Value:</b></p>
<pre>(((MDB_page2 *)(void *)(p))-&gt;mp2_ptrs)</pre>

 <h3>#define PAGEHDRSZ ((unsigned) offsetof(<b>MDB_page</b>, mp_ptrs))</h3>
<p>Size of the page header, excluding dynamic data at the end</p> <h3>#define METADATA( p)</h3>
<p><b>Value:</b></p>
<pre>((void *)((char *)(p) + PAGEHDRSZ))</pre>

<p>Address of first usable data byte in a page, after the header</p> <h3>#define PAGEBASE ((<b>MDB_DEVEL</b>) ? <b>PAGEHDRSZ</b> : 0)</h3>
<p>ITS#7713, change PAGEBASE to handle 65536 byte pages</p> <h3>#define NUMKEYS( p)</h3>
<p><b>Value:</b></p>
<pre>((MP_LOWER(p) - (PAGEHDRSZ-PAGEBASE)) &gt;&gt; 1)</pre>

<p>Number of nodes on a page</p> <h3>#define SIZELEFT( p)</h3>
<p><b>Value:</b></p>
<pre>(indx_t)(MP_UPPER(p) - MP_LOWER(p))</pre>

<p>The amount of space remaining in the page</p> <h3>#define PAGEFILL( env, p)</h3>
<p><b>Value:</b></p>
<pre>                (1000L * ((env)-&gt;me_psize - PAGEHDRSZ - SIZELEFT(p)) / \
                ((env)-&gt;me_psize - PAGEHDRSZ))</pre>

<p>The percentage of space used in the page, in tenths of a percent.</p> <h3>#define FILL_THRESHOLD 250</h3>
<p>The minimum page fill factor, in tenths of a percent. Pages emptier than this are candidates for merging.</p> <h3>#define IS_LEAF( p)</h3>
<p><b>Value:</b></p>
<pre>F_ISSET(MP_FLAGS(p), P_LEAF)</pre>

<p>Test if a page is a leaf page</p> <h3>#define IS_LEAF2( p)</h3>
<p><b>Value:</b></p>
<pre>F_ISSET(MP_FLAGS(p), P_LEAF2)</pre>

<p>Test if a page is a LEAF2 page</p> <h3>#define IS_BRANCH( p)</h3>
<p><b>Value:</b></p>
<pre>F_ISSET(MP_FLAGS(p), P_BRANCH)</pre>

<p>Test if a page is a branch page</p> <h3>#define IS_OVERFLOW( p)</h3>
<p><b>Value:</b></p>
<pre>F_ISSET(MP_FLAGS(p), P_OVERFLOW)</pre>

<p>Test if a page is an overflow page</p> <h3>#define IS_SUBP( p)</h3>
<p><b>Value:</b></p>
<pre>F_ISSET(MP_FLAGS(p), P_SUBP)</pre>

<p>Test if a page is a sub page</p> <h3>#define OVPAGES( size, psize)</h3>
<p><b>Value:</b></p>
<pre>((PAGEHDRSZ-1 + (size)) / (psize) + 1)</pre>

<p>The number of overflow pages needed to store the given size.</p> <h3>#define NEXT_LOOSE_PAGE( p)</h3>
<p><b>Value:</b></p>
<pre>(*(MDB_page **)((p) + 2))</pre>

<p>Link in <b>MDB_txn</b>.mt_loose_pgs list. Kept outside the page header, which is needed when reusing the page.</p> <h3>#define NODESIZE offsetof(<b>MDB_node</b>, mn_data)</h3>
<p>Size of the node header, excluding dynamic data at the end</p> <h3>#define PGNO_TOPWORD ((<b>pgno_t</b>)-1 &gt; 0xffffffffu ? 32 : 0)</h3>
<p>Bit position of top word in page number, for shifting mn_flags</p> <h3>#define INDXSIZE( k)</h3>
<p><b>Value:</b></p>
<pre>(NODESIZE + ((k) == NULL ? 0 : (k)-&gt;mv_size))</pre>

<p>Size of a node in a branch page with a given key. This is just the node header plus the key, there is no data.</p> <h3>#define LEAFSIZE( k, d)</h3>
<p><b>Value:</b></p>
<pre>(NODESIZE + (k)-&gt;mv_size + (d)-&gt;mv_size)</pre>

<p>Size of a node in a leaf page with a given key and data. This is node header plus key plus data size.</p> <h3>#define NODEPTR( p, i)</h3>
<p><b>Value:</b></p>
<pre>((MDB_node *)((char *)(p) + MP_PTRS(p)[i] + PAGEBASE))</pre>

<p>Address of node <b>i</b> in page <b>p</b></p> <h3>#define NODEKEY( node)</h3>
<p><b>Value:</b></p>
<pre>(void *)((node)-&gt;mn_data)</pre>

<p>Address of the key for the node</p> <h3>#define NODEDATA( node)</h3>
<p><b>Value:</b></p>
<pre>(void *)((char *)(node)-&gt;mn_data + (node)-&gt;mn_ksize)</pre>

<p>Address of the data for a node</p> <h3>#define NODEPGNO( node)</h3>
<p><b>Value:</b></p>
<pre>    ((node)-&gt;mn_lo | ((pgno_t) (node)-&gt;mn_hi &lt;&lt; 16) | \
     (PGNO_TOPWORD ? ((pgno_t) (node)-&gt;mn_flags &lt;&lt; PGNO_TOPWORD) : 0))</pre>

<p>Get the page number pointed to by a branch node</p> <h3>#define SETPGNO( node, pgno)</h3>
<p><b>Value:</b></p>
<pre>    do { \
    (node)-&gt;mn_lo = (pgno) &amp; 0xffff; (node)-&gt;mn_hi = (pgno) &gt;&gt; 16; \
    if (PGNO_TOPWORD) (node)-&gt;mn_flags = (pgno) &gt;&gt; PGNO_TOPWORD; } while(0)</pre>

<p>Set the page number in a branch node</p> <h3>#define NODEDSZ( node)</h3>
<p><b>Value:</b></p>
<pre>((node)-&gt;mn_lo | ((unsigned)(node)-&gt;mn_hi &lt;&lt; 16))</pre>

<p>Get the size of the data in a leaf node</p> <h3>#define SETDSZ( node, size)</h3>
<p><b>Value:</b></p>
<pre>    do { \
    (node)-&gt;mn_lo = (size) &amp; 0xffff; (node)-&gt;mn_hi = (size) &gt;&gt; 16;} while(0)</pre>

<p>Set the size of the data for a leaf node</p> <h3>#define NODEKSZ( node)</h3>
<p><b>Value:</b></p>
<pre>((node)-&gt;mn_ksize)</pre>

<p>The size of a key in a node</p> <h3>#define COPY_PGNO( dst, src)</h3>
<p><b>Value:</b></p>
<pre>    do { \
    unsigned short *s, *d;  \
    s = (unsigned short *)&amp;(src);   \
    d = (unsigned short *)&amp;(dst);   \
    *d++ = *s++;    \
    *d = *s;    \
} while (0)</pre>

<p>Copy a page number from src to dst</p> <h3>#define LEAF2KEY( p, i, ks)</h3>
<p><b>Value:</b></p>
<pre>((char *)(p) + PAGEHDRSZ + ((i)*(ks)))</pre>

<p>The address of a key in a LEAF2 page. LEAF2 pages are used for <b>MDB_DUPFIXED</b> sorted-duplicate sub-DBs. There are no node headers, keys are stored contiguously.</p> <h3>#define MDB_GET_KEY( node, keyptr)</h3>
<p><b>Value:</b></p>
<pre>    { if ((keyptr) != NULL) { \
    (keyptr)-&gt;mv_size = NODEKSZ(node); (keyptr)-&gt;mv_data = NODEKEY(node); } }</pre>

<p>Set the <b>node's</b> key into <b>keyptr</b>, if requested.</p> <h3>#define MDB_GET_KEY2( node, key)</h3>
<p><b>Value:</b></p>
<pre>{ key.mv_size = NODEKSZ(node); key.mv_data = NODEKEY(node); }</pre>

<p>Set the <b>node's</b> key into <b>key</b>.</p> <h3>#define MDB_VALID 0x8000</h3>
<p>DB handle is valid, for me_dbflags</p> <h3>#define VALID_FLAGS</h3>
<p><b>Value:</b></p>
<pre>    (MDB_REVERSEKEY|MDB_DUPSORT|MDB_INTEGERKEY|MDB_DUPFIXED|\
    MDB_INTEGERDUP|MDB_REVERSEDUP|MDB_CREATE)</pre>

<p><b>mdb_dbi_open()</b> flags</p> <h3>#define FREE_DBI 0</h3>
<p>Handle for the DB used to track free pages.</p> <h3>#define MAIN_DBI 1</h3>
<p>Handle for the default DB.</p> <h3>#define CORE_DBS 2</h3>
<p>Number of DBs in metapage (free and main) - also hardcoded elsewhere</p> <h3>#define NUM_METAS 2</h3>
<p>Number of meta pages - also hardcoded elsewhere</p> <h3>#define CURSOR_STACK 32</h3>
<p>Enough space for 2^32 nodes with minimum of 2 keys per node. I.e., plenty. At 4 keys per node, enough for 2^64 nodes, so there's probably no need to raise this on a 64 bit machine.</p> <h3>#define XCURSOR_INITED( mc)</h3>
<p><b>Value:</b></p>
<pre>    ((mc)-&gt;mc_xcursor &amp;&amp; ((mc)-&gt;mc_xcursor-&gt;mx_cursor.mc_flags &amp; C_INITIALIZED))</pre>

<p>Check if there is an inited xcursor</p> <h3>#define XCURSOR_REFRESH( mc, top, mp)</h3>
<p><b>Value:</b></p>
<pre>    do { \
    MDB_page *xr_pg = (mp); \
    MDB_node *xr_node; \
    if (!XCURSOR_INITED(mc) || (mc)-&gt;mc_ki[top] &gt;= NUMKEYS(xr_pg)) break; \
    xr_node = NODEPTR(xr_pg, (mc)-&gt;mc_ki[top]); \
    if ((xr_node-&gt;mn_flags &amp; (F_DUPDATA|F_SUBDATA)) == F_DUPDATA) \
        (mc)-&gt;mc_xcursor-&gt;mx_cursor.mc_pg[0] = NODEDATA(xr_node); \
} while (0)</pre>

<p>Update the xcursor's sub-page pointer, if any, in <b>mc</b>. Needed when the node which contains the sub-page may have moved. Called with leaf page <b>mp</b> = mc-&gt;mc_pg[<b>top</b>].</p> <h3>#define MDB_COMMIT_PAGES 64</h3>
<p>max number of pages to commit in one writev() call</p> <h3>#define MAX_WRITE (0x40000000U &gt;&gt; (sizeof(ssize_t) == 4))</h3>
<p>max bytes to write in one call</p> <h3>#define TXN_DBI_EXIST( txn, dbi, validity)</h3>
<p><b>Value:</b></p>
<pre>    ((txn) &amp;&amp; (dbi)&lt;(txn)-&gt;mt_numdbs &amp;&amp; ((txn)-&gt;mt_dbflags[dbi] &amp; (validity)))</pre>

<p>Check <b>txn</b> and <b>dbi</b> arguments to a function</p> <h3>#define TXN_DBI_CHANGED( txn, dbi)</h3>
<p><b>Value:</b></p>
<pre>    ((txn)-&gt;mt_dbiseqs[dbi] != (txn)-&gt;mt_env-&gt;me_dbiseqs[dbi])</pre>

<p>Check for misused <b>dbi</b> handles</p> <h3>#define MDB_END_NAMES</h3>
<p><b>Value:</b></p>
<pre>    {&quot;committed&quot;, &quot;empty-commit&quot;, &quot;abort&quot;, &quot;reset&quot;, \
    &quot;reset-tmp&quot;, &quot;fail-begin&quot;, &quot;fail-beginchild&quot;}</pre>

 <h3>#define MDB_END_OPMASK 0x0F</h3>
<p>mask for <b>mdb_txn_end()</b> operation number</p> <h3>#define MDB_END_UPDATE 0x10</h3>
<p>update env state (DBIs)</p> <h3>#define MDB_END_FREE 0x20</h3>
<p>free txn unless it is <b>MDB_env</b>.me_txn0</p> <h3>#define MDB_END_SLOT <b>MDB_NOTLS</b></h3>
<p>release any reader slot if <b>MDB_NOTLS</b></p> <h3>#define MDB_SPLIT_REPLACE <b>MDB_APPENDDUP</b></h3>
<p>newkey is not new</p> <h3>#define mdb_env_close0( env, excl)</h3>
<p><b>Value:</b></p>
<pre>mdb_env_close1(env)</pre>

 <h3>#define mdb_cmp_clong <b>mdb_cmp_cint</b></h3>
<p>Compare two items pointing at size_t's of unknown alignment.</p> <h3>#define mdb_cassert( mc, expr)</h3>
<p><b>Value:</b></p>
<pre>mdb_assert0((mc)-&gt;mc_txn-&gt;mt_env, expr, #expr)</pre>

<p><a href="/docs/linux/man/3-assert/">assert</a>(3) variant in cursor context</p> <h3>#define mdb_tassert( txn, expr)</h3>
<p><b>Value:</b></p>
<pre>mdb_assert0((txn)-&gt;mt_env, expr, #expr)</pre>

<p><a href="/docs/linux/man/3-assert/">assert</a>(3) variant in transaction context</p> <h3>#define mdb_eassert( env, expr)</h3>
<p><b>Value:</b></p>
<pre>mdb_assert0(env, expr, #expr)</pre>

<p><a href="/docs/linux/man/3-assert/">assert</a>(3) variant in environment context</p> <h3>#define mdb_assert0( env, expr, expr_txt)</h3>
<p><b>Value:</b></p>
<pre>        ((expr) ? (void)0 : \
        mdb_assert_fail(env, expr_txt, mdb_func_, __FILE__, __LINE__))</pre>

 <h3>#define MDB_NAME( str)</h3>
<p><b>Value:</b></p>
<pre>str</pre>

<p><b>mdb_nchar_t</b>[] string literal</p> <h3>#define mdb_name_cpy strcpy</h3>
<p>Copy name (<b>mdb_nchar_t</b> string)</p> <h3>#define MDB_SUFFLEN 9</h3>
<p>Max string length in <b>mdb_suffixes</b>[]</p> <h3>#define mdb_fname_destroy( fname)</h3>
<p><b>Value:</b></p>
<pre>    do { if ((fname).mn_alloced) free((fname).mn_val); } while (0)</pre>

<p>Destroy <b>fname</b> from <b>mdb_fname_init()</b></p> <h3>#define CHANGEABLE (<b>MDB_NOSYNC</b>|<b>MDB_NOMETASYNC</b>|<b>MDB_MAPASYNC</b>|<b>MDB_NOMEMINIT</b>)</h3>
<p>Only a subset of the <b>Environment Flags</b> flags can be changed at runtime. Changing other flags requires closing the environment and re-opening it with the new flags.</p> <h3>#define CHANGELESS</h3>
<p><b>Value:</b></p>
<pre>    (MDB_FIXEDMAP|MDB_NOSUBDIR|MDB_RDONLY| \
    MDB_WRITEMAP|MDB_NOTLS|MDB_NOLOCK|MDB_NORDAHEAD)</pre>

 <h3>#define MDB_NOSPILL 0x8000</h3>
<p>Do not spill pages to disk if txn is getting full, may fail instead</p> <h3>#define WITH_CURSOR_TRACKING( mn, act)</h3>
<p><b>Value:</b></p>
<pre>    do { \
    MDB_cursor dummy, *tracked, **tp = &amp;(mn).mc_txn-&gt;mt_cursors[mn.mc_dbi]; \
    if ((mn).mc_flags &amp; C_SUB) { \
        dummy.mc_flags =  C_INITIALIZED; \
        dummy.mc_xcursor = (MDB_xcursor *)&amp;(mn);    \
        tracked = &amp;dummy; \
    } else { \
        tracked = &amp;(mn); \
    } \
    tracked-&gt;mc_next = *tp; \
    *tp = tracked; \
    { act; } \
    *tp = tracked-&gt;mc_next; \
} while (0)</pre>

<p>Perform <b>act</b> while tracking temporary cursor <b>mn</b></p> <h3>#define MDB_EOF 0x10</h3>
<p><b>mdb_env_copyfd1()</b> is done reading</p> <h2>Typedef Documentation</h2> <h3>typedef <b>MDB_ID</b> <b>pgno_t</b></h3>
<p>A page number in the database. Note that 64 bit page numbers are overkill, since pages themselves already represent 12-13 bits of addressable memory, and the OS will always limit applications to a maximum of 63 bits of address space.</p>

<p><b>Note</b></p>
<p>In the <b>MDB_node</b> structure, we only store 48 bits of this value, which thus limits us to only 60 bits of addressable data.</p> <h3>typedef <b>MDB_ID</b> <b>txnid_t</b></h3>
<p>A transaction ID. See struct <b>MDB_txn.mt_txnid</b> for details.</p> <h3>typedef uint16_t <b>indx_t</b></h3>
<p>Used for offsets within a single page. Since memory pages are typically 4 or 8KB in size, 12-13 bits, this is plenty.</p> <h3>typedef char <b>mdb_nchar_t</b></h3>
<p>Character type for file names: char on Unix, wchar_t on Windows</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>mdb_fopen_type</b></h3>
<p>File type, access mode etc. for <b>mdb_fopen()</b></p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>MDB_O_RDONLY </i></b></dt> 
<dd>for RDONLY me_fd</dd> 
<dt><b><i>MDB_O_RDWR </i></b></dt> 
<dd>for me_fd</dd> 
<dt><b><i>MDB_O_META </i></b></dt> 
<dd>for me_mfd</dd> 
<dt><b><i>MDB_O_COPY </i></b></dt> 
<dd>for <b>mdb_env_copy()</b></dd> 
<dt><b><i>MDB_O_MASK </i></b></dt> 
<dd>Bitmask for open() flags in enum <b>mdb_fopen_type</b>. The other bits distinguish otherwise-equal MDB_O_* constants from each other.</dd> 
<dt><b><i>MDB_O_LOCKS </i></b></dt> 
<dd>for me_lfd</dd>
</dl> <h2>Function Documentation</h2> <h3>int mdb_page_alloc (<b>MDB_cursor</b> * mc, int num, <b>MDB_page</b> ** mp) [static]</h3>
<p>Allocate page numbers and memory for writing. Maintain me_pglast, me_pghead and mt_next_pgno. Set <b>MDB_TXN_ERROR</b> on failure.</p>

<p>If there are free pages available from older transactions, they are re-used first. Otherwise allocate a new page at mt_next_pgno. Do not modify the freedB, just merge freeDB records into me_pghead[] and move me_pglast to say which records were consumed. Only this function can create me_pghead and move me_pglast/mt_next_pgno.</p>
<p><b>Parameters</b></p>
<p><i>mc</i> cursor A cursor handle identifying the transaction and database for which we are allocating.
<br/>
<i>num</i> the number of pages to allocate.
<br/>
<i>mp</i> Address of the allocated page(s). Requests for multiple pages will always be satisfied by a single contiguous chunk of memory.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero on failure.</p> <h3>int mdb_page_new (<b>MDB_cursor</b> * mc, uint32_t flags, int num, <b>MDB_page</b> ** mp) [static]</h3>
<p>Allocate and initialize new pages for a database. Set <b>MDB_TXN_ERROR</b> on failure.</p>
<p><b>Parameters</b></p>
<p><i>mc</i> a cursor on the database being added to.
<br/>
<i>flags</i> flags defining what type of page is being allocated.
<br/>
<i>num</i> the number of pages to allocate. This is usually 1, unless allocating overflow pages for a large record.
<br/>
<i>mp</i> Address of a page, or NULL on failure.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero on failure.</p> <h3>int mdb_page_touch (<b>MDB_cursor</b> * mc) [static]</h3>
<p>Touch a page: make it dirty and re-insert into tree with updated pgno. Set <b>MDB_TXN_ERROR</b> on failure.</p>
<p><b>Parameters</b></p>
<p><i>mc</i> cursor pointing to the page to be touched</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero on failure.</p> <h3>void mdb_txn_end (<b>MDB_txn</b> * txn, unsigned mode) [static]</h3>
<p>End a transaction, except successful commit of a nested transaction. May be called twice for readonly txns: First reset it, then abort.</p>
<p><b>Parameters</b></p>
<p><i>txn</i> the transaction handle to end
<br/>
<i>mode</i> why and how to end the transaction</p> <h3>int mdb_page_get (<b>MDB_cursor</b> * mc, <b>pgno_t</b> pgno, <b>MDB_page</b> ** ret, int * lvl) [static]</h3>
<p>Find the address of the page corresponding to a given page number. Set <b>MDB_TXN_ERROR</b> on failure.</p>
<p><b>Parameters</b></p>
<p><i>mc</i> the cursor accessing the page.
<br/>
<i>pgno</i> the page number for the page to retrieve.
<br/>
<i>ret</i> address of a pointer where the page's address will be stored.
<br/>
<i>lvl</i> dirty_list inheritance level of found page. 1=current txn, 0=mapped page.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero on failure.</p> <h3>int mdb_page_search_root (<b>MDB_cursor</b> * mc, <b>MDB_val</b> * key, int flags) [static]</h3>
<p>Finish <b>mdb_page_search()</b> / <b>mdb_page_search_lowest()</b>. The cursor is at the root page, set up the rest of it.</p> <h3>int mdb_page_search (<b>MDB_cursor</b> * mc, <b>MDB_val</b> * key, int flags) [static]</h3>
<p>Search for the page a given key should be in. Push it and its parent pages on the cursor stack.</p>
<p><b>Parameters</b></p>
<p><i>mc</i> the cursor for this operation.
<br/>
<i>key</i> the key to search for, or NULL for first/last page.
<br/>
<i>flags</i> If MDB_PS_MODIFY is set, visited pages in the DB are touched (updated with new page numbers). If MDB_PS_FIRST or MDB_PS_LAST is set, find first or last leaf. This is used by <b>mdb_cursor_first()</b> and <b>mdb_cursor_last()</b>. If MDB_PS_ROOTONLY set, just fetch root node, no further lookups.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero on failure.</p> <h3>int mdb_page_merge (<b>MDB_cursor</b> * csrc, <b>MDB_cursor</b> * cdst) [static]</h3>
<p>Merge one page into another. The nodes from the page pointed to by <b>csrc</b> will be copied to the page pointed to by <b>cdst</b> and then the <b>csrc</b> page will be freed.</p>
<p><b>Parameters</b></p>
<p><i>csrc</i> Cursor pointing to the source page.
<br/>
<i>cdst</i> Cursor pointing to the destination page.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero on failure.</p> <h3>int mdb_page_split (<b>MDB_cursor</b> * mc, <b>MDB_val</b> * newkey, <b>MDB_val</b> * newdata, <b>pgno_t</b> newpgno, unsigned int nflags) [static]</h3>
<p>Split a page and insert a new node. Set <b>MDB_TXN_ERROR</b> on failure.</p>
<p><b>Parameters</b></p>
<p><i>mc</i> Cursor pointing to the page and desired insertion index. The cursor will be updated to point to the actual page and index where the node got inserted after the split.
<br/>
<i>newkey</i> The key for the newly inserted node.
<br/>
<i>newdata</i> The data for the newly inserted node.
<br/>
<i>newpgno</i> The page number, if the new node is a branch node.
<br/>
<i>nflags</i> The <b>NODE_ADD_FLAGS</b> for the new node.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero on failure.</p> <h3>int ESECT mdb_env_read_header (<b>MDB_env</b> * env, <b>MDB_meta</b> * meta) [static]</h3>
<p>Read the environment parameters of a DB environment before mapping it into memory.</p>
<p><b>Parameters</b></p>
<p><i>env</i> the environment handle
<br/>
<i>meta</i> address of where to store the meta information</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero on failure.</p> <h3><b>MDB_meta</b> * mdb_env_pick_meta (const <b>MDB_env</b> * env) [static]</h3>
<p>Check both meta pages to see which one is newer.</p>
<p><b>Parameters</b></p>
<p><i>env</i> the environment handle</p>
<p><b>Returns</b></p>
<p>newest <b>MDB_meta</b>.</p> <h3>int mdb_env_write_meta (<b>MDB_txn</b> * txn) [static]</h3>
<p>Update the environment info to commit a transaction.</p>
<p><b>Parameters</b></p>
<p><i>txn</i> the transaction that's being committed</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero on failure.</p> <h3>void ESECT mdb_env_close0 (<b>MDB_env</b> * env, int excl) [static]</h3>
<p>Destroy resources from <b>mdb_env_open()</b>, clear our readers &amp; DBIs</p> <h3><b>MDB_node</b> * mdb_node_search (<b>MDB_cursor</b> * mc, <b>MDB_val</b> * key, int * exactp) [static]</h3>
<p>Search for key within a page, using binary search. Returns the smallest entry larger or equal to the key. If exactp is non-null, stores whether the found entry was an exact match in *exactp (1 or 0). Updates the cursor index with the index of the found entry. If no entry larger or equal to the key is found, returns NULL.</p> <h3>int mdb_node_add (<b>MDB_cursor</b> * mc, <b>indx_t</b> indx, <b>MDB_val</b> * key, <b>MDB_val</b> * data, <b>pgno_t</b> pgno, unsigned int flags) [static]</h3>
<p>Add a node to the page pointed to by the cursor. Set <b>MDB_TXN_ERROR</b> on failure.</p>
<p><b>Parameters</b></p>
<p><i>mc</i> The cursor for this operation.
<br/>
<i>indx</i> The index on the page where the new node should be added.
<br/>
<i>key</i> The key for the new node.
<br/>
<i>data</i> The data for the new node, if any.
<br/>
<i>pgno</i> The page number, if adding a branch node.
<br/>
<i>flags</i> Flags for the node.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero on failure. Possible errors are:</p><ul> <li>ENOMEM - failed to allocate overflow pages for the node.</li> <li>MDB_PAGE_FULL - there is insufficient room in the page. This error should never happen since all callers already calculate the page's free space before calling this function.</li>
</ul> <h3>void mdb_node_del (<b>MDB_cursor</b> * mc, int ksize) [static]</h3>
<p>Delete the specified node from a page.</p>
<p><b>Parameters</b></p>
<p><i>mc</i> Cursor pointing to the node to delete.
<br/>
<i>ksize</i> The size of a node. Only used if the page is part of a <b>MDB_DUPFIXED</b> database.</p> <h3>void mdb_node_shrink (<b>MDB_page</b> * mp, <b>indx_t</b> indx) [static]</h3>
<p>Compact the main page after deleting a node on a subpage.</p>
<p><b>Parameters</b></p>
<p><i>mp</i> The main page to operate on.
<br/>
<i>indx</i> The index of the subpage on the main page.</p> <h3>int mdb_node_move (<b>MDB_cursor</b> * csrc, <b>MDB_cursor</b> * cdst, int fromleft) [static]</h3>
<p>Move a node from csrc to cdst.</p> <h3>int mdb_node_read (<b>MDB_cursor</b> * mc, <b>MDB_node</b> * leaf, <b>MDB_val</b> * data) [static]</h3>
<p>Return the data associated with a given node.</p>
<p><b>Parameters</b></p>
<p><i>mc</i> The cursor for this operation.
<br/>
<i>leaf</i> The node being read.
<br/>
<i>data</i> Updated to point to the node's data.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero on failure.</p> <h3>size_t mdb_leaf_size (<b>MDB_env</b> * env, <b>MDB_val</b> * key, <b>MDB_val</b> * data) [static]</h3>
<p>Calculate the size of a leaf node. The size depends on the environment's page size; if a data item is too large it will be put onto an overflow page and the node size will only include the key and not the data. Sizes are always rounded up to an even number of bytes, to guarantee 2-byte alignment of the <b>MDB_node</b> headers.</p>
<p><b>Parameters</b></p>
<p><i>env</i> The environment handle.
<br/>
<i>key</i> The key for the node.
<br/>
<i>data</i> The data for the node.</p>
<p><b>Returns</b></p>
<p>The number of bytes needed to store the node.</p> <h3>size_t mdb_branch_size (<b>MDB_env</b> * env, <b>MDB_val</b> * key) [static]</h3>
<p>Calculate the size of a branch node. The size should depend on the environment's page size but since we currently don't support spilling large keys onto overflow pages, it's simply the size of the <b>MDB_node</b> header plus the size of the key. Sizes are always rounded up to an even number of bytes, to guarantee 2-byte alignment of the <b>MDB_node</b> headers.</p>
<p><b>Parameters</b></p>
<p><i>env</i> The environment handle.
<br/>
<i>key</i> The key for the node.</p>
<p><b>Returns</b></p>
<p>The number of bytes needed to store the node.</p> <h3>int mdb_rebalance (<b>MDB_cursor</b> * mc) [static]</h3>
<p>Rebalance the tree after a delete operation.</p>
<p><b>Parameters</b></p>
<p><i>mc</i> Cursor pointing to the page where rebalancing should begin.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero on failure.</p> <h3>int mdb_update_key (<b>MDB_cursor</b> * mc, <b>MDB_val</b> * key) [static]</h3>
<p>Replace the key for a branch node with a new key. Set <b>MDB_TXN_ERROR</b> on failure.</p>
<p><b>Parameters</b></p>
<p><i>mc</i> Cursor pointing to the node to operate on.
<br/>
<i>key</i> The new key to use.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero on failure.</p> <h3>void mdb_cursor_pop (<b>MDB_cursor</b> * mc) [static]</h3>
<p>Pop a page off the top of the cursor's stack.</p> <h3>int mdb_cursor_push (<b>MDB_cursor</b> * mc, <b>MDB_page</b> * mp) [static]</h3>
<p>Push a page onto the top of the cursor's stack. Set <b>MDB_TXN_ERROR</b> on failure.</p> <h3>int mdb_cursor_del0 (<b>MDB_cursor</b> * mc) [static]</h3>
<p>Complete a delete operation started by <b>mdb_cursor_del()</b>.</p> <h3>int mdb_cursor_sibling (<b>MDB_cursor</b> * mc, int move_right) [static]</h3>
<p>Find a sibling for a page. Replaces the page at the top of the cursor's stack with the specified sibling, if one exists.</p>
<p><b>Parameters</b></p>
<p><i>mc</i> The cursor for this operation.
<br/>
<i>move_right</i> Non-zero if the right sibling is requested, otherwise the left sibling.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero on failure.</p> <h3>int mdb_cursor_next (<b>MDB_cursor</b> * mc, <b>MDB_val</b> * key, <b>MDB_val</b> * data, <b>MDB_cursor_op</b> op) [static]</h3>
<p>Move the cursor to the next data item.</p> <h3>int mdb_cursor_prev (<b>MDB_cursor</b> * mc, <b>MDB_val</b> * key, <b>MDB_val</b> * data, <b>MDB_cursor_op</b> op) [static]</h3>
<p>Move the cursor to the previous data item.</p> <h3>int mdb_cursor_set (<b>MDB_cursor</b> * mc, <b>MDB_val</b> * key, <b>MDB_val</b> * data, <b>MDB_cursor_op</b> op, int * exactp) [static]</h3>
<p>Set the cursor on a specific data item.</p> <h3>int mdb_cursor_first (<b>MDB_cursor</b> * mc, <b>MDB_val</b> * key, <b>MDB_val</b> * data) [static]</h3>
<p>Move the cursor to the first item in the database.</p> <h3>int mdb_cursor_last (<b>MDB_cursor</b> * mc, <b>MDB_val</b> * key, <b>MDB_val</b> * data) [static]</h3>
<p>Move the cursor to the last item in the database.</p> <h3>void mdb_cursor_init (<b>MDB_cursor</b> * mc, <b>MDB_txn</b> * txn, <b>MDB_dbi</b> dbi, <b>MDB_xcursor</b> * mx) [static]</h3>
<p>Initialize a cursor for a given transaction and database.</p> <h3>void mdb_xcursor_init0 (<b>MDB_cursor</b> * mc) [static]</h3>
<p>Initial setup of a sorted-dups cursor. Sorted duplicates are implemented as a sub-database for the given key. The duplicate data items are actually keys of the sub-database. Operations on the duplicate data items are performed using a sub-cursor initialized when the sub-database is first accessed. This function does the preliminary setup of the sub-cursor, filling in the fields that depend only on the parent DB.</p>
<p><b>Parameters</b></p>
<p><i>mc</i> The main cursor whose sorted-dups cursor is to be initialized.</p> <h3>void mdb_xcursor_init1 (<b>MDB_cursor</b> * mc, <b>MDB_node</b> * node) [static]</h3>
<p>Final setup of a sorted-dups cursor. Sets up the fields that depend on the data from the main cursor.</p>
<p><b>Parameters</b></p>
<p><i>mc</i> The main cursor whose sorted-dups cursor is to be initialized.
<br/>
<i>node</i> The data containing the <b>MDB_db</b> record for the sorted-dup database.</p> <h3>void mdb_xcursor_init2 (<b>MDB_cursor</b> * mc, <b>MDB_xcursor</b> * src_mx, int new_dupdata) [static]</h3>
<p>Fixup a sorted-dups cursor due to underlying update. Sets up some fields that depend on the data from the main cursor. Almost the same as init1, but skips initialization steps if the xcursor had already been used.</p>
<p><b>Parameters</b></p>
<p><i>mc</i> The main cursor whose sorted-dups cursor is to be fixed up.
<br/>
<i>src_mx</i> The xcursor of an up-to-date cursor.
<br/>
<i>new_dupdata</i> True if converting from a non-<b>F_DUPDATA</b> item.</p> <h3>int mdb_drop0 (<b>MDB_cursor</b> * mc, int subs) [static]</h3>
<p>Add all the DB's pages to the free list.</p>
<p><b>Parameters</b></p>
<p><i>mc</i> Cursor on the DB to free.
<br/>
<i>subs</i> non-Zero to check for sub-DBs in this DB.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero on failure.</p> <h3>void mdb_default_cmp (<b>MDB_txn</b> * txn, <b>MDB_dbi</b> dbi) [static]</h3>
<p>Set the default comparison functions for a database. Called immediately after a database is opened to set the defaults. The user can then override them with <b>mdb_set_compare()</b> or <b>mdb_set_dupsort()</b>.</p>
<p><b>Parameters</b></p>
<p><i>txn</i> A transaction handle returned by <b>mdb_txn_begin()</b>
<br/>
<i>dbi</i> A database handle returned by <b>mdb_dbi_open()</b></p> <h3>int ESECT mdb_reader_check0 (<b>MDB_env</b> * env, int rlocked, int * dead) [static]</h3>
<p>As <b>mdb_reader_check()</b>. <b>rlocked</b> is set if caller locked <b>me_rmutex</b>.</p> <h3>char *ESECT mdb_version (int * major, int * minor, int * patch)</h3>
<p>Return the LMDB library version information. Return the library version info.</p> <h3>char * mdb_strerror (int err)</h3>
<p>Return a string describing a given error code. This function is a superset of the ANSI C X3.159-1989 (ANSI C) <a href="/docs/linux/man/3-strerror/">strerror</a>(3) function. If the error code is greater than or equal to 0, then the string returned by the system function <a href="/docs/linux/man/3-strerror/">strerror</a>(3) is returned. If the error code is less than 0, an error string corresponding to the LMDB library error is returned. See <b>Return Codes</b> for a list of LMDB-specific error codes.</p>
<p><b>Parameters</b></p>
<p><i>err</i> The error code</p>
<p><b>Return values</b></p>
<p><i>error message</i> The description of the error</p> <h3>int mdb_cmp (<b>MDB_txn</b> * txn, <b>MDB_dbi</b> dbi, const <b>MDB_val</b> * a, const <b>MDB_val</b> * b)</h3>
<p>Compare two data items according to a particular database. This returns a comparison as if the two data items were keys in the specified database.</p>
<p><b>Parameters</b></p>
<p><i>txn</i> A transaction handle returned by <b>mdb_txn_begin()</b>
<br/>
<i>dbi</i> A database handle returned by <b>mdb_dbi_open()</b>
<br/>
<i>a</i> The first item to compare
<br/>
<i>b</i> The second item to compare</p>
<p><b>Returns</b></p>
<p>&lt; 0 if a &lt; b, 0 if a == b, &gt; 0 if a &gt; b</p> <h3>int mdb_dcmp (<b>MDB_txn</b> * txn, <b>MDB_dbi</b> dbi, const <b>MDB_val</b> * a, const <b>MDB_val</b> * b)</h3>
<p>Compare two data items according to a particular database. This returns a comparison as if the two items were data items of the specified database. The database must have the <b>MDB_DUPSORT</b> flag.</p>
<p><b>Parameters</b></p>
<p><i>txn</i> A transaction handle returned by <b>mdb_txn_begin()</b>
<br/>
<i>dbi</i> A database handle returned by <b>mdb_dbi_open()</b>
<br/>
<i>a</i> The first item to compare
<br/>
<i>b</i> The second item to compare</p>
<p><b>Returns</b></p>
<p>&lt; 0 if a &lt; b, 0 if a == b, &gt; 0 if a &gt; b</p> <h3><b>MDB_page</b> * mdb_page_malloc (<b>MDB_txn</b> * txn, unsigned num) [static]</h3>
<p>Allocate memory for a page. Re-use old malloc'd pages first for singletons, otherwise just malloc. Set <b>MDB_TXN_ERROR</b> on failure.</p> <h3>void mdb_page_free (<b>MDB_env</b> * env, <b>MDB_page</b> * mp) [static]</h3>
<p>Free a single page. Saves single pages to a list, for future reuse. (This is not used for multi-page overflow pages.)</p> <h3>void mdb_dpage_free (<b>MDB_env</b> * env, <b>MDB_page</b> * dp) [static]</h3>
<p>Free a dirty page</p> <h3>void mdb_dlist_free (<b>MDB_txn</b> * txn) [static]</h3>
<p>Return all dirty pages to dpage list</p> <h3>int mdb_page_loose (<b>MDB_cursor</b> * mc, <b>MDB_page</b> * mp) [static]</h3>
<p>Loosen or free a single page. Saves single pages to a list for future reuse in this same txn. It has been pulled from the freeDB and already resides on the dirty list, but has been deleted. Use these pages first before pulling again from the freeDB.</p>

<p>If the page wasn't dirtied in this txn, just add it to this txn's free list.</p> <h3>int mdb_pages_xkeep (<b>MDB_cursor</b> * mc, unsigned pflags, int all) [static]</h3>
<p>Set or clear P_KEEP in dirty, non-overflow, non-sub pages watched by txn.</p>
<p><b>Parameters</b></p>
<p><i>mc</i> A cursor handle for the current operation.
<br/>
<i>pflags</i> Flags of the pages to update: P_DIRTY to set P_KEEP, P_DIRTY|P_KEEP to clear it.
<br/>
<i>all</i> No shortcuts. Needed except after a full <b>mdb_page_flush()</b>.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero on failure.</p> <h3>int mdb_page_flush (<b>MDB_txn</b> * txn, int keep) [static]</h3>
<p>Flush (some) dirty pages to the map, after clearing their dirty flag.</p>
<p><b>Parameters</b></p>
<p><i>txn</i> the transaction that's being committed
<br/>
<i>keep</i> number of initial pages in dirty_list to keep dirty.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero on failure.</p> <h3>int mdb_page_spill (<b>MDB_cursor</b> * m0, <b>MDB_val</b> * key, <b>MDB_val</b> * data) [static]</h3>
<p>Spill pages from the dirty list back to disk. This is intended to prevent running into <b>MDB_TXN_FULL</b> situations, but note that they may still occur in a few cases: 1) our estimate of the txn size could be too small. Currently this seems unlikely, except with a large number of <b>MDB_MULTIPLE</b> items. 2) child txns may run out of space if their parents dirtied a lot of pages and never spilled them. TODO: we probably should do a preemptive spill during <b>mdb_txn_begin()</b> of a child txn, if the parent's dirty_room is below a given threshold.</p>

<p>Otherwise, if not using nested txns, it is expected that apps will not run into <b>MDB_TXN_FULL</b> any more. The pages are flushed to disk the same way as for a txn commit, e.g. their P_DIRTY flag is cleared. If the txn never references them again, they can be left alone. If the txn only reads them, they can be used without any fuss. If the txn writes them again, they can be dirtied immediately without going thru all of the work of <b>mdb_page_touch()</b>. Such references are handled by <b>mdb_page_unspill()</b>.</p>

<p>Also note, we never spill DB root pages, nor pages of active cursors, because we'll need these back again soon anyway. And in nested txns, we can't spill a page in a child txn if it was already spilled in a parent txn. That would alter the parent txns' data even though the child hasn't committed yet, and we'd have no way to undo it if the child aborted.</p>

<p><b>Parameters</b></p>
<p><i>m0</i> cursor A cursor handle identifying the transaction and database for which we are checking space.
<br/>
<i>key</i> For a put operation, the key being stored.
<br/>
<i>data</i> For a put operation, the data being stored.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero on failure.</p> <h3><b>txnid_t</b> mdb_find_oldest (<b>MDB_txn</b> * txn) [static]</h3>
<p>Find oldest txnid still referenced. Expects txn-&gt;mt_txnid &gt; 0.</p> <h3>void mdb_page_dirty (<b>MDB_txn</b> * txn, <b>MDB_page</b> * mp) [static]</h3>
<p>Add a page to the txn's dirty list</p> <h3>void mdb_page_copy (<b>MDB_page</b> * dst, <b>MDB_page</b> * src, unsigned int psize) [static]</h3>
<p>Copy the used portions of a non-overflow page.</p>
<p><b>Parameters</b></p>
<p><i>dst</i> page to copy into
<br/>
<i>src</i> page to copy from
<br/>
<i>psize</i> size of a page</p> <h3>int mdb_page_unspill (<b>MDB_txn</b> * txn, <b>MDB_page</b> * mp, <b>MDB_page</b> ** ret) [static]</h3>
<p>Pull a page off the txn's spill list, if present. If a page being referenced was spilled to disk in this txn, bring it back and make it dirty/writable again.</p>
<p><b>Parameters</b></p>
<p><i>txn</i> the transaction handle.
<br/>
<i>mp</i> the page being referenced. It must not be dirty.
<br/>
<i>ret</i> the writable page, if any. ret is unchanged if mp wasn't spilled.</p> <h3>int mdb_env_sync (<b>MDB_env</b> * env, int force)</h3>
<p>Flush the data buffers to disk. Data is always written to disk when <b>mdb_txn_commit()</b> is called, but the operating system may keep it buffered. LMDB always flushes the OS buffers upon commit as well, unless the environment was opened with <b>MDB_NOSYNC</b> or in part <b>MDB_NOMETASYNC</b>. This call is not valid if the environment was opened with <b>MDB_RDONLY</b>.</p>
<p><b>Parameters</b></p>
<p><i>env</i> An environment handle returned by <b>mdb_env_create()</b>
<br/>
<i>force</i> If non-zero, force a synchronous flush. Otherwise if the environment has the <b>MDB_NOSYNC</b> flag set the flushes will be omitted, and with <b>MDB_MAPASYNC</b> they will be asynchronous.</p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><ul> <li>EACCES - the environment is read-only.</li> <li>EINVAL - an invalid parameter was specified.</li> <li>EIO - an error occurred during synchronization.</li>
</ul> <h3>int mdb_cursor_shadow (<b>MDB_txn</b> * src, <b>MDB_txn</b> * dst) [static]</h3>
<p>Back up parent txn's cursors, then grab the originals for tracking</p> <h3>void mdb_cursors_close (<b>MDB_txn</b> * txn, unsigned merge) [static]</h3>
<p>Close this write txn's cursors, give parent txn's cursors back to parent.</p>
<p><b>Parameters</b></p>
<p><i>txn</i> the transaction handle.
<br/>
<i>merge</i> true to keep changes to parent cursors, false to revert.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero on failure.</p> <h3>int mdb_reader_pid (<b>MDB_env</b> * env, enum Pidlock_op op, MDB_PID_T pid) [static]</h3>
<p>Set or check a pid lock. Set returns 0 on success. Check returns 0 if the process is certainly dead, nonzero if it may be alive (the lock exists or an error happened so we do not know).</p>

<p>On Windows Pidset is a no-op, we merely check for the existence of the process with the given pid. On POSIX we use a single byte lock on the lockfile, set at an offset equal to the pid.</p> <h3>int mdb_txn_renew0 (<b>MDB_txn</b> * txn) [static]</h3>
<p>Common code for <b>mdb_txn_begin()</b> and <b>mdb_txn_renew()</b>.</p>
<p><b>Parameters</b></p>
<p><i>txn</i> the transaction handle to initialize</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero on failure.</p> <h3>int mdb_txn_renew (<b>MDB_txn</b> * txn)</h3>
<p>Renew a read-only transaction. This acquires a new reader lock for a transaction handle that had been released by <b>mdb_txn_reset()</b>. It must be called before a reset transaction may be used again.</p>
<p><b>Parameters</b></p>
<p><i>txn</i> A transaction handle returned by <b>mdb_txn_begin()</b></p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><ul> <li><b>MDB_PANIC</b> - a fatal error occurred earlier and the environment must be shut down.</li> <li>EINVAL - an invalid parameter was specified.</li>
</ul> <h3>int mdb_txn_begin (<b>MDB_env</b> * env, <b>MDB_txn</b> * parent, unsigned int flags, <b>MDB_txn</b> ** txn)</h3>
<p>Create a transaction for use with the environment. The transaction handle may be discarded using <b>mdb_txn_abort()</b> or <b>mdb_txn_commit()</b>.</p>
<p><b>Note</b></p>
<p>A transaction and its cursors must only be used by a single thread, and a thread may only have a single transaction at a time. If <b>MDB_NOTLS</b> is in use, this does not apply to read-only transactions.</p>
<p>Cursors may not span transactions.</p> <p><b>Parameters</b></p>
<p><i>env</i> An environment handle returned by <b>mdb_env_create()</b>
<br/>
<i>parent</i> If this parameter is non-NULL, the new transaction will be a nested transaction, with the transaction indicated by <b>parent</b> as its parent. Transactions may be nested to any level. A parent transaction and its cursors may not issue any other operations than mdb_txn_commit and mdb_txn_abort while it has active child transactions.
<br/>
<i>flags</i> Special options for this transaction. This parameter must be set to 0 or by bitwise OR'ing together one or more of the values described here.</p><dl> 
<dt>•</dt> 
<dd><b>MDB_RDONLY</b> This transaction will not perform any write operations.</dd>
</dl>
<p><i>txn</i> Address where the new <b>MDB_txn</b> handle will be stored</p> <p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><ul> <li><b>MDB_PANIC</b> - a fatal error occurred earlier and the environment must be shut down.</li> <li><b>MDB_MAP_RESIZED</b> - another process wrote data beyond this <b>MDB_env</b>'s mapsize and this environment's map must be resized as well. See <b>mdb_env_set_mapsize()</b>.</li> <li><b>MDB_READERS_FULL</b> - a read-only transaction was requested and the reader lock table is full. See <b>mdb_env_set_maxreaders()</b>.</li> <li>ENOMEM - out of memory.</li>
</ul> <h3><b>MDB_env</b> * mdb_txn_env (<b>MDB_txn</b> * txn)</h3>
<p>Returns the transaction's <b>MDB_env</b>.</p>
<p><b>Parameters</b></p>
<p><i>txn</i> A transaction handle returned by <b>mdb_txn_begin()</b></p> <h3>size_t mdb_txn_id (<b>MDB_txn</b> * txn)</h3>
<p>Return the transaction's ID. This returns the identifier associated with this transaction. For a read-only transaction, this corresponds to the snapshot being read; concurrent readers will frequently have the same transaction ID.</p>

<p><b>Parameters</b></p>
<p><i>txn</i> A transaction handle returned by <b>mdb_txn_begin()</b></p>
<p><b>Returns</b></p>
<p>A transaction ID, valid if input is an active transaction.</p> <h3>void mdb_dbis_update (<b>MDB_txn</b> * txn, int keep) [static]</h3>
<p>Export or close DBI handles opened in this txn.</p> <h3>void mdb_txn_reset (<b>MDB_txn</b> * txn)</h3>
<p>Reset a read-only transaction. Abort the transaction like <b>mdb_txn_abort()</b>, but keep the transaction handle. <b>mdb_txn_renew()</b> may reuse the handle. This saves allocation overhead if the process will start a new read-only transaction soon, and also locking overhead if <b>MDB_NOTLS</b> is in use. The reader table lock is released, but the table slot stays tied to its thread or <b>MDB_txn</b>. Use <b>mdb_txn_abort()</b> to discard a reset handle, and to free its lock table slot if MDB_NOTLS is in use. Cursors opened within the transaction must not be used again after this call, except with <b>mdb_cursor_renew()</b>. Reader locks generally don't interfere with writers, but they keep old versions of database pages allocated. Thus they prevent the old pages from being reused when writers commit new data, and so under heavy load the database size may grow much more rapidly than otherwise.</p>
<p><b>Parameters</b></p>
<p><i>txn</i> A transaction handle returned by <b>mdb_txn_begin()</b></p> <h3>void mdb_txn_abort (<b>MDB_txn</b> * txn)</h3>
<p>Abandon all the operations of the transaction instead of saving them. The transaction handle is freed. It and its cursors must not be used again after this call, except with <b>mdb_cursor_renew()</b>.</p>
<p><b>Note</b></p>
<p>Earlier documentation incorrectly said all cursors would be freed. Only write-transactions free cursors.</p>
<p><b>Parameters</b></p>
<p><i>txn</i> A transaction handle returned by <b>mdb_txn_begin()</b></p> <h3>int mdb_freelist_save (<b>MDB_txn</b> * txn) [static]</h3>
<p>Save the freelist as of this transaction to the freeDB. This changes the freelist. Keep trying until it stabilizes.</p> <h3>int mdb_txn_commit (<b>MDB_txn</b> * txn)</h3>
<p>Commit all the operations of a transaction into the database. The transaction handle is freed. It and its cursors must not be used again after this call, except with <b>mdb_cursor_renew()</b>.</p>
<p><b>Note</b></p>
<p>Earlier documentation incorrectly said all cursors would be freed. Only write-transactions free cursors.</p>
<p><b>Parameters</b></p>
<p><i>txn</i> A transaction handle returned by <b>mdb_txn_begin()</b></p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><ul> <li>EINVAL - an invalid parameter was specified.</li> <li>ENOSPC - no more disk space.</li> <li>EIO - a low-level I/O error occurred while writing.</li> <li>ENOMEM - out of memory.</li>
</ul> <h3>void ESECT mdb_env_init_meta0 (<b>MDB_env</b> * env, <b>MDB_meta</b> * meta) [static]</h3>
<p>Fill in most of the zeroed <b>MDB_meta</b> for an empty database environment</p> <h3>int ESECT mdb_env_init_meta (<b>MDB_env</b> * env, <b>MDB_meta</b> * meta) [static]</h3>
<p>Write the environment parameters of a freshly created DB environment.</p>
<p><b>Parameters</b></p>
<p><i>env</i> the environment handle
<br/>
<i>meta</i> the <b>MDB_meta</b> to write</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero on failure.</p> <h3>int ESECT mdb_env_create (<b>MDB_env</b> ** env)</h3>
<p>Create an LMDB environment handle. This function allocates memory for a <b>MDB_env</b> structure. To release the allocated memory and discard the handle, call <b>mdb_env_close()</b>. Before the handle may be used, it must be opened using <b>mdb_env_open()</b>. Various other options may also need to be set before opening the handle, e.g. <b>mdb_env_set_mapsize()</b>, <b>mdb_env_set_maxreaders()</b>, <b>mdb_env_set_maxdbs()</b>, depending on usage requirements.</p>
<p><b>Parameters</b></p>
<p><i>env</i> The address where the new handle will be stored</p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success.</p> <h3>int ESECT mdb_env_set_mapsize (<b>MDB_env</b> * env, size_t size)</h3>
<p>Set the size of the memory map to use for this environment. The size should be a multiple of the OS page size. The default is 10485760 bytes. The size of the memory map is also the maximum size of the database. The value should be chosen as large as possible, to accommodate future growth of the database. This function should be called after <b>mdb_env_create()</b> and before <b>mdb_env_open()</b>. It may be called at later times if no transactions are active in this process. Note that the library does not check for this condition, the caller must ensure it explicitly.</p>

<p>The new size takes effect immediately for the current process but will not be persisted to any others until a write transaction has been committed by the current process. Also, only mapsize increases are persisted into the environment.</p>

<p>If the mapsize is increased by another process, and data has grown beyond the range of the current mapsize, <b>mdb_txn_begin()</b> will return <b>MDB_MAP_RESIZED</b>. This function may be called with a size of zero to adopt the new size.</p>

<p>Any attempt to set a size smaller than the space already consumed by the environment will be silently changed to the current size of the used space.</p>
<p><b>Parameters</b></p>
<p><i>env</i> An environment handle returned by <b>mdb_env_create()</b>
<br/>
<i>size</i> The size in bytes</p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><dl> 
<dt>•</dt> 
<dd>EINVAL - an invalid parameter was specified, or the environment has an active write transaction.</dd>
</dl> <h3>int ESECT mdb_env_set_maxdbs (<b>MDB_env</b> * env, <b>MDB_dbi</b> dbs)</h3>
<p>Set the maximum number of named databases for the environment. This function is only needed if multiple databases will be used in the environment. Simpler applications that use the environment as a single unnamed database can ignore this option. This function may only be called after <b>mdb_env_create()</b> and before <b>mdb_env_open()</b>.</p>

<p>Currently a moderate number of slots are cheap but a huge number gets expensive: 7-120 words per transaction, and every <b>mdb_dbi_open()</b> does a linear search of the opened slots.</p>
<p><b>Parameters</b></p>
<p><i>env</i> An environment handle returned by <b>mdb_env_create()</b>
<br/>
<i>dbs</i> The maximum number of databases</p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><dl> 
<dt>•</dt> 
<dd>EINVAL - an invalid parameter was specified, or the environment is already open.</dd>
</dl> <h3>int ESECT mdb_env_set_maxreaders (<b>MDB_env</b> * env, unsigned int readers)</h3>
<p>Set the maximum number of threads/reader slots for the environment. This defines the number of slots in the lock table that is used to track readers in the the environment. The default is 126. Starting a read-only transaction normally ties a lock table slot to the current thread until the environment closes or the thread exits. If MDB_NOTLS is in use, <b>mdb_txn_begin()</b> instead ties the slot to the <b>MDB_txn</b> object until it or the <b>MDB_env</b> object is destroyed. This function may only be called after <b>mdb_env_create()</b> and before <b>mdb_env_open()</b>.</p>
<p><b>Parameters</b></p>
<p><i>env</i> An environment handle returned by <b>mdb_env_create()</b>
<br/>
<i>readers</i> The maximum number of reader lock table slots</p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><dl> 
<dt>•</dt> 
<dd>EINVAL - an invalid parameter was specified, or the environment is already open.</dd>
</dl> <h3>int ESECT mdb_env_get_maxreaders (<b>MDB_env</b> * env, unsigned int * readers)</h3>
<p>Get the maximum number of threads/reader slots for the environment.</p>
<p><b>Parameters</b></p>
<p><i>env</i> An environment handle returned by <b>mdb_env_create()</b>
<br/>
<i>readers</i> Address of an integer to store the number of readers</p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><dl> 
<dt>•</dt> 
<dd>EINVAL - an invalid parameter was specified.</dd>
</dl> <h3>int ESECT mdb_fname_init (const char * path, unsigned envflags, <b>MDB_name</b> * fname) [static]</h3>
<p>Set up filename + scratch area for filename suffix, for opening files. It should be freed with <b>mdb_fname_destroy()</b>. On Windows, paths are converted from char *UTF-8 to wchar_t *UTF-16.</p>

<p><b>Parameters</b></p>
<p><i>path</i> Pathname for <b>mdb_env_open()</b>.
<br/>
<i>envflags</i> Whether a subdir and/or lockfile will be used.
<br/>
<i>fname</i> Resulting filename, with room for a suffix if necessary.</p> <h3>int ESECT mdb_fopen (const <b>MDB_env</b> * env, <b>MDB_name</b> * fname, enum <b>mdb_fopen_type</b> which, <b>mdb_mode_t</b> mode, <b>HANDLE</b> * res) [static]</h3>
<p>Open an LMDB file.</p>
<p><b>Parameters</b></p>
<p><i>env</i> The LMDB environment.
<br/>
<i>fname</i> Path from from <b>mdb_fname_init()</b>. A suffix is appended if necessary to create the filename, without changing mn_len.
<br/>
<i>which</i> Determines file type, access mode, etc.
<br/>
<i>mode</i> The Unix permissions for the file, if we create it.
<br/>
<i>res</i> Resulting file handle.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero on failure.</p> <h3>int ESECT mdb_env_open2 (<b>MDB_env</b> * env) [static]</h3>
<p>Further setup required for opening an LMDB environment</p> <h3>void mdb_env_reader_dest (void * ptr) [static]</h3>
<p>Release a reader thread's slot in the reader lock table. This function is called automatically when a thread exits.</p>
<p><b>Parameters</b></p>
<p><i>ptr</i> This points to the slot in the reader lock table.</p> <h3>int ESECT mdb_env_share_locks (<b>MDB_env</b> * env, int * excl) [static]</h3>
<p>Downgrade the exclusive lock on the region back to shared</p> <h3>int ESECT mdb_env_excl_lock (<b>MDB_env</b> * env, int * excl) [static]</h3>
<p>Try to get exclusive lock, otherwise shared. Maintain *excl = -1: no/unknown lock, 0: shared, 1: exclusive.</p> <h3>int ESECT mdb_env_setup_locks (<b>MDB_env</b> * env, <b>MDB_name</b> * fname, int mode, int * excl) [static]</h3>
<p>Open and/or initialize the lock region for the environment.</p>
<p><b>Parameters</b></p>
<p><i>env</i> The LMDB environment.
<br/>
<i>fname</i> Filename + scratch area, from <b>mdb_fname_init()</b>.
<br/>
<i>mode</i> The Unix permissions for the file, if we create it.
<br/>
<i>excl</i> In -1, out lock type: -1 none, 0 shared, 1 exclusive</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero on failure.</p> <h3>int ESECT mdb_env_open (<b>MDB_env</b> * env, const char * path, unsigned int flags, <b>mdb_mode_t</b> mode)</h3>
<p>Open an environment handle. If this function fails, <b>mdb_env_close()</b> must be called to discard the <b>MDB_env</b> handle.</p>
<p><b>Parameters</b></p>
<p><i>env</i> An environment handle returned by <b>mdb_env_create()</b>
<br/>
<i>path</i> The directory in which the database files reside. This directory must already exist and be writable.
<br/>
<i>flags</i> Special options for this environment. This parameter must be set to 0 or by bitwise OR'ing together one or more of the values described here. Flags set by <b>mdb_env_set_flags()</b> are also used.</p><ul> <li><b>MDB_FIXEDMAP</b> use a fixed address for the mmap region. This flag must be specified when creating the environment, and is stored persistently in the environment. If successful, the memory map will always reside at the same virtual address and pointers used to reference data items in the database will be constant across multiple invocations. This option may not always work, depending on how the operating system has allocated memory to shared libraries and other uses. The feature is highly experimental.</li> <li><b>MDB_NOSUBDIR</b> By default, LMDB creates its environment in a directory whose pathname is given in <b>path</b>, and creates its data and lock files under that directory. With this option, <b>path</b> is used as-is for the database main data file. The database lock file is the <b>path</b> with &quot;-lock&quot; appended.</li> <li><b>MDB_RDONLY</b> Open the environment in read-only mode. No write operations will be allowed. LMDB will still modify the lock file - except on read-only filesystems, where LMDB does not use locks.</li> <li><b>MDB_WRITEMAP</b> Use a writeable memory map unless MDB_RDONLY is set. This uses fewer mallocs but loses protection from application bugs like wild pointer writes and other bad updates into the database. This may be slightly faster for DBs that fit entirely in RAM, but is slower for DBs larger than RAM. Incompatible with nested transactions. Do not mix processes with and without MDB_WRITEMAP on the same environment. This can defeat durability (<b>mdb_env_sync</b> etc).</li> <li><b>MDB_NOMETASYNC</b> Flush system buffers to disk only once per transaction, omit the metadata flush. Defer that until the system flushes files to disk, or next non-MDB_RDONLY commit or <b>mdb_env_sync()</b>. This optimization maintains database integrity, but a system crash may undo the last committed transaction. I.e. it preserves the ACI (atomicity, consistency, isolation) but not D (durability) database property. This flag may be changed at any time using <b>mdb_env_set_flags()</b>.</li> <li><b>MDB_NOSYNC</b> Don't flush system buffers to disk when committing a transaction. This optimization means a system crash can corrupt the database or lose the last transactions if buffers are not yet flushed to disk. The risk is governed by how often the system flushes dirty buffers to disk and how often <b>mdb_env_sync()</b> is called. However, if the filesystem preserves write order and the <b>MDB_WRITEMAP</b> flag is not used, transactions exhibit ACI (atomicity, consistency, isolation) properties and only lose D (durability). I.e. database integrity is maintained, but a system crash may undo the final transactions. Note that (<b>MDB_NOSYNC</b> | <b>MDB_WRITEMAP</b>) leaves the system with no hint for when to write transactions to disk, unless <b>mdb_env_sync()</b> is called. (<b>MDB_MAPASYNC</b> | <b>MDB_WRITEMAP</b>) may be preferable. This flag may be changed at any time using <b>mdb_env_set_flags()</b>.</li> <li><b>MDB_MAPASYNC</b> When using <b>MDB_WRITEMAP</b>, use asynchronous flushes to disk. As with <b>MDB_NOSYNC</b>, a system crash can then corrupt the database or lose the last transactions. Calling <b>mdb_env_sync()</b> ensures on-disk database integrity until next commit. This flag may be changed at any time using <b>mdb_env_set_flags()</b>.</li> <li><b>MDB_NOTLS</b> Don't use Thread-Local Storage. Tie reader locktable slots to <b>MDB_txn</b> objects instead of to threads. I.e. <b>mdb_txn_reset()</b> keeps the slot reserved for the <b>MDB_txn</b> object. A thread may use parallel read-only transactions. A read-only transaction may span threads if the user synchronizes its use. Applications that multiplex many user threads over individual OS threads need this option. Such an application must also serialize the write transactions in an OS thread, since LMDB's write locking is unaware of the user threads.</li> <li><b>MDB_NOLOCK</b> Don't do any locking. If concurrent access is anticipated, the caller must manage all concurrency itself. For proper operation the caller must enforce single-writer semantics, and must ensure that no readers are using old transactions while a writer is active. The simplest approach is to use an exclusive lock so that no readers may be active at all when a writer begins.</li> <li><b>MDB_NORDAHEAD</b> Turn off readahead. Most operating systems perform readahead on read requests by default. This option turns it off if the OS supports it. Turning it off may help random read performance when the DB is larger than RAM and system RAM is full. The option is not implemented on Windows.</li> <li><b>MDB_NOMEMINIT</b> Don't initialize malloc'd memory before writing to unused spaces in the data file. By default, memory for pages written to the data file is obtained using malloc. While these pages may be reused in subsequent transactions, freshly malloc'd pages will be initialized to zeroes before use. This avoids persisting leftover data from other code (that used the heap and subsequently freed the memory) into the data file. Note that many other system libraries may allocate and free memory from the heap for arbitrary uses. E.g., stdio may use the heap for file I/O buffers. This initialization step has a modest performance cost so some applications may want to disable it using this flag. This option can be a problem for applications which handle sensitive data like passwords, and it makes memory checkers like Valgrind noisy. This flag is not needed with <b>MDB_WRITEMAP</b>, which writes directly to the mmap instead of using malloc for pages. The initialization is also skipped if <b>MDB_RESERVE</b> is used; the caller is expected to overwrite all of the memory that was reserved in that case. This flag may be changed at any time using <b>mdb_env_set_flags()</b>.</li>
</ul>
<p><i>mode</i> The UNIX permissions to set on created files and semaphores. This parameter is ignored on Windows.</p> <p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><ul> <li><b>MDB_VERSION_MISMATCH</b> - the version of the LMDB library doesn't match the version that created the database environment.</li> <li><b>MDB_INVALID</b> - the environment file headers are corrupted.</li> <li>ENOENT - the directory specified by the path parameter doesn't exist.</li> <li>EACCES - the user didn't have permission to access the environment files.</li> <li>EAGAIN - the environment was locked by another process.</li>
</ul> <h3>void ESECT mdb_env_close (<b>MDB_env</b> * env)</h3>
<p>Close the environment and release the memory map. Only a single thread may call this function. All transactions, databases, and cursors must already be closed before calling this function. Attempts to use any such handles after calling this function will cause a SIGSEGV. The environment handle will be freed and must not be used again after this call.</p>
<p><b>Parameters</b></p>
<p><i>env</i> An environment handle returned by <b>mdb_env_create()</b></p> <h3>int mdb_cmp_long (const <b>MDB_val</b> * a, const <b>MDB_val</b> * b) [static]</h3>
<p>Compare two items pointing at aligned size_t's</p> <h3>int mdb_cmp_int (const <b>MDB_val</b> * a, const <b>MDB_val</b> * b) [static]</h3>
<p>Compare two items pointing at aligned unsigned int's.</p>

<p>This is also set as <b>MDB_INTEGERDUP</b>|<b>MDB_DUPFIXED</b>'s <b>MDB_dbx</b>.md_dcmp, but <b>mdb_cmp_clong()</b> is called instead if the data type is size_t.</p> <h3>int mdb_cmp_cint (const <b>MDB_val</b> * a, const <b>MDB_val</b> * b) [static]</h3>
<p>Compare two items pointing at unsigned ints of unknown alignment. Nodes and keys are guaranteed to be 2-byte aligned.</p> <h3>int mdb_cmp_memn (const <b>MDB_val</b> * a, const <b>MDB_val</b> * b) [static]</h3>
<p>Compare two items lexically</p> <h3>int mdb_cmp_memnr (const <b>MDB_val</b> * a, const <b>MDB_val</b> * b) [static]</h3>
<p>Compare two items in reverse byte order</p> <h3>int mdb_page_search_lowest (<b>MDB_cursor</b> * mc) [static]</h3>
<p>Search for the lowest key under the current branch page. This just bypasses a NUMKEYS check in the current page before calling <b>mdb_page_search_root()</b>, because the callers are all in situations where the current page is known to be underfilled.</p> <h3>int mdb_get (<b>MDB_txn</b> * txn, <b>MDB_dbi</b> dbi, <b>MDB_val</b> * key, <b>MDB_val</b> * data)</h3>
<p>Get items from a database. This function retrieves key/data pairs from the database. The address and length of the data associated with the specified <b>key</b> are returned in the structure to which <b>data</b> refers. If the database supports duplicate keys (<b>MDB_DUPSORT</b>) then the first data item for the key will be returned. Retrieval of other items requires the use of <b>mdb_cursor_get()</b>.</p>

<p><b>Note</b></p>
<p>The memory pointed to by the returned values is owned by the database. The caller need not dispose of the memory, and may not modify it in any way. For values returned in a read-only transaction any modification attempts will cause a SIGSEGV.</p>
<p>Values returned from the database are valid only until a subsequent update operation, or the end of the transaction.</p> <p><b>Parameters</b></p>
<p><i>txn</i> A transaction handle returned by <b>mdb_txn_begin()</b>
<br/>
<i>dbi</i> A database handle returned by <b>mdb_dbi_open()</b>
<br/>
<i>key</i> The key to search for in the database
<br/>
<i>data</i> The data corresponding to the key</p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><ul> <li><b>MDB_NOTFOUND</b> - the key was not in the database.</li> <li>EINVAL - an invalid parameter was specified.</li>
</ul> <h3>int mdb_cursor_get (<b>MDB_cursor</b> * cursor, <b>MDB_val</b> * key, <b>MDB_val</b> * data, <b>MDB_cursor_op</b> op)</h3>
<p>Retrieve by cursor. This function retrieves key/data pairs from the database. The address and length of the key are returned in the object to which <b>key</b> refers (except for the case of the <b>MDB_SET</b> option, in which the <b>key</b> object is unchanged), and the address and length of the data are returned in the object to which <b>data</b> refers. See <b>mdb_get()</b> for restrictions on using the output values.</p>
<p><b>Parameters</b></p>
<p><i>cursor</i> A cursor handle returned by <b>mdb_cursor_open()</b>
<br/>
<i>key</i> The key for a retrieved item
<br/>
<i>data</i> The data of a retrieved item
<br/>
<i>op</i> A cursor operation <b>MDB_cursor_op</b></p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><ul> <li><b>MDB_NOTFOUND</b> - no matching key found.</li> <li>EINVAL - an invalid parameter was specified.</li>
</ul> <h3>int mdb_cursor_touch (<b>MDB_cursor</b> * mc) [static]</h3>
<p>Touch all the pages in the cursor stack. Set mc_top. Makes sure all the pages are writable, before attempting a write operation.</p>
<p><b>Parameters</b></p>
<p><i>mc</i> The cursor to operate on.</p> <h3>int mdb_cursor_put (<b>MDB_cursor</b> * cursor, <b>MDB_val</b> * key, <b>MDB_val</b> * data, unsigned int flags)</h3>
<p>Store by cursor. This function stores key/data pairs into the database. The cursor is positioned at the new item, or on failure usually near it.</p>
<p><b>Note</b></p>
<p>Earlier documentation incorrectly said errors would leave the state of the cursor unchanged.</p>
<p><b>Parameters</b></p>
<p><i>cursor</i> A cursor handle returned by <b>mdb_cursor_open()</b>
<br/>
<i>key</i> The key operated on.
<br/>
<i>data</i> The data operated on.
<br/>
<i>flags</i> Options for this operation. This parameter must be set to 0 or one of the values described here.</p><ul> <li><b>MDB_CURRENT</b> - replace the item at the current cursor position. The <b>key</b> parameter must still be provided, and must match it. If using sorted duplicates (<b>MDB_DUPSORT</b>) the data item must still sort into the same place. This is intended to be used when the new data is the same size as the old. Otherwise it will simply perform a delete of the old record followed by an insert.</li> <li><b>MDB_NODUPDATA</b> - enter the new key/data pair only if it does not already appear in the database. This flag may only be specified if the database was opened with <b>MDB_DUPSORT</b>. The function will return <b>MDB_KEYEXIST</b> if the key/data pair already appears in the database.</li> <li><b>MDB_NOOVERWRITE</b> - enter the new key/data pair only if the key does not already appear in the database. The function will return <b>MDB_KEYEXIST</b> if the key already appears in the database, even if the database supports duplicates (<b>MDB_DUPSORT</b>).</li> <li><b>MDB_RESERVE</b> - reserve space for data of the given size, but don't copy the given data. Instead, return a pointer to the reserved space, which the caller can fill in later - before the next update operation or the transaction ends. This saves an extra memcpy if the data is being generated later. This flag must not be specified if the database was opened with <b>MDB_DUPSORT</b>.</li> <li><b>MDB_APPEND</b> - append the given key/data pair to the end of the database. No key comparisons are performed. This option allows fast bulk loading when keys are already known to be in the correct order. Loading unsorted keys with this flag will cause a <b>MDB_KEYEXIST</b> error.</li> <li><b>MDB_APPENDDUP</b> - as above, but for sorted dup data.</li> <li><b>MDB_MULTIPLE</b> - store multiple contiguous data elements in a single request. This flag may only be specified if the database was opened with <b>MDB_DUPFIXED</b>. The <b>data</b> argument must be an array of two MDB_vals. The mv_size of the first <b>MDB_val</b> must be the size of a single data element. The mv_data of the first <b>MDB_val</b> must point to the beginning of the array of contiguous data elements. The mv_size of the second <b>MDB_val</b> must be the count of the number of data elements to store. On return this field will be set to the count of the number of elements actually written. The mv_data of the second <b>MDB_val</b> is unused.</li>
</ul> <p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><ul> <li><b>MDB_MAP_FULL</b> - the database is full, see <b>mdb_env_set_mapsize()</b>.</li> <li><b>MDB_TXN_FULL</b> - the transaction has too many dirty pages.</li> <li>EACCES - an attempt was made to write in a read-only transaction.</li> <li>EINVAL - an invalid parameter was specified.</li>
</ul> <h3>int mdb_cursor_del (<b>MDB_cursor</b> * cursor, unsigned int flags)</h3>
<p>Delete current key/data pair. This function deletes the key/data pair to which the cursor refers. This does not invalidate the cursor, so operations such as MDB_NEXT can still be used on it. Both MDB_NEXT and MDB_GET_CURRENT will return the same record after this operation.</p>
<p><b>Parameters</b></p>
<p><i>cursor</i> A cursor handle returned by <b>mdb_cursor_open()</b>
<br/>
<i>flags</i> Options for this operation. This parameter must be set to 0 or one of the values described here.</p><dl> 
<dt>•</dt> 
<dd><b>MDB_NODUPDATA</b> - delete all of the data items for the current key. This flag may only be specified if the database was opened with <b>MDB_DUPSORT</b>.</dd>
</dl> <p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><ul> <li>EACCES - an attempt was made to write in a read-only transaction.</li> <li>EINVAL - an invalid parameter was specified.</li>
</ul> <h3>int mdb_cursor_open (<b>MDB_txn</b> * txn, <b>MDB_dbi</b> dbi, <b>MDB_cursor</b> ** cursor)</h3>
<p>Create a cursor handle. A cursor is associated with a specific transaction and database. A cursor cannot be used when its database handle is closed. Nor when its transaction has ended, except with <b>mdb_cursor_renew()</b>. It can be discarded with <b>mdb_cursor_close()</b>. A cursor in a write-transaction can be closed before its transaction ends, and will otherwise be closed when its transaction ends. A cursor in a read-only transaction must be closed explicitly, before or after its transaction ends. It can be reused with <b>mdb_cursor_renew()</b> before finally closing it.</p>
<p><b>Note</b></p>
<p>Earlier documentation said that cursors in every transaction were closed when the transaction committed or aborted.</p>
<p><b>Parameters</b></p>
<p><i>txn</i> A transaction handle returned by <b>mdb_txn_begin()</b>
<br/>
<i>dbi</i> A database handle returned by <b>mdb_dbi_open()</b>
<br/>
<i>cursor</i> Address where the new <b>MDB_cursor</b> handle will be stored</p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><dl> 
<dt>•</dt> 
<dd>EINVAL - an invalid parameter was specified.</dd>
</dl> <h3>int mdb_cursor_renew (<b>MDB_txn</b> * txn, <b>MDB_cursor</b> * cursor)</h3>
<p>Renew a cursor handle. A cursor is associated with a specific transaction and database. Cursors that are only used in read-only transactions may be re-used, to avoid unnecessary malloc/free overhead. The cursor may be associated with a new read-only transaction, and referencing the same database handle as it was created with. This may be done whether the previous transaction is live or dead.</p>
<p><b>Parameters</b></p>
<p><i>txn</i> A transaction handle returned by <b>mdb_txn_begin()</b>
<br/>
<i>cursor</i> A cursor handle returned by <b>mdb_cursor_open()</b></p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><dl> 
<dt>•</dt> 
<dd>EINVAL - an invalid parameter was specified.</dd>
</dl> <h3>int mdb_cursor_count (<b>MDB_cursor</b> * cursor, size_t * countp)</h3>
<p>Return count of duplicates for current key. This call is only valid on databases that support sorted duplicate data items <b>MDB_DUPSORT</b>.</p>
<p><b>Parameters</b></p>
<p><i>cursor</i> A cursor handle returned by <b>mdb_cursor_open()</b>
<br/>
<i>countp</i> Address where the count will be stored</p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><dl> 
<dt>•</dt> 
<dd>EINVAL - cursor is not initialized, or an invalid parameter was specified.</dd>
</dl> <h3>void mdb_cursor_close (<b>MDB_cursor</b> * cursor)</h3>
<p>Close a cursor handle. The cursor handle will be freed and must not be used again after this call. Its transaction must still be live if it is a write-transaction.</p>
<p><b>Parameters</b></p>
<p><i>cursor</i> A cursor handle returned by <b>mdb_cursor_open()</b></p> <h3><b>MDB_txn</b> * mdb_cursor_txn (<b>MDB_cursor</b> * cursor)</h3>
<p>Return the cursor's transaction handle.</p>
<p><b>Parameters</b></p>
<p><i>cursor</i> A cursor handle returned by <b>mdb_cursor_open()</b></p> <h3><b>MDB_dbi</b> mdb_cursor_dbi (<b>MDB_cursor</b> * cursor)</h3>
<p>Return the cursor's database handle.</p>
<p><b>Parameters</b></p>
<p><i>cursor</i> A cursor handle returned by <b>mdb_cursor_open()</b></p> <h3>void mdb_cursor_copy (const <b>MDB_cursor</b> * csrc, <b>MDB_cursor</b> * cdst) [static]</h3>
<p>Copy the contents of a cursor.</p>
<p><b>Parameters</b></p>
<p><i>csrc</i> The cursor to copy from.
<br/>
<i>cdst</i> The cursor to copy to.</p> <h3>int mdb_del (<b>MDB_txn</b> * txn, <b>MDB_dbi</b> dbi, <b>MDB_val</b> * key, <b>MDB_val</b> * data)</h3>
<p>Delete items from a database. This function removes key/data pairs from the database. If the database does not support sorted duplicate data items (<b>MDB_DUPSORT</b>) the data parameter is ignored. If the database supports sorted duplicates and the data parameter is NULL, all of the duplicate data items for the key will be deleted. Otherwise, if the data parameter is non-NULL only the matching data item will be deleted. This function will return <b>MDB_NOTFOUND</b> if the specified key/data pair is not in the database.</p>
<p><b>Parameters</b></p>
<p><i>txn</i> A transaction handle returned by <b>mdb_txn_begin()</b>
<br/>
<i>dbi</i> A database handle returned by <b>mdb_dbi_open()</b>
<br/>
<i>key</i> The key to delete from the database
<br/>
<i>data</i> The data to delete</p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><ul> <li>EACCES - an attempt was made to write in a read-only transaction.</li> <li>EINVAL - an invalid parameter was specified.</li>
</ul> <h3>int mdb_put (<b>MDB_txn</b> * txn, <b>MDB_dbi</b> dbi, <b>MDB_val</b> * key, <b>MDB_val</b> * data, unsigned int flags)</h3>
<p>Store items into a database. This function stores key/data pairs in the database. The default behavior is to enter the new key/data pair, replacing any previously existing key if duplicates are disallowed, or adding a duplicate data item if duplicates are allowed (<b>MDB_DUPSORT</b>).</p>
<p><b>Parameters</b></p>
<p><i>txn</i> A transaction handle returned by <b>mdb_txn_begin()</b>
<br/>
<i>dbi</i> A database handle returned by <b>mdb_dbi_open()</b>
<br/>
<i>key</i> The key to store in the database
<br/>
<i>data</i> The data to store
<br/>
<i>flags</i> Special options for this operation. This parameter must be set to 0 or by bitwise OR'ing together one or more of the values described here.</p><ul> <li><b>MDB_NODUPDATA</b> - enter the new key/data pair only if it does not already appear in the database. This flag may only be specified if the database was opened with <b>MDB_DUPSORT</b>. The function will return <b>MDB_KEYEXIST</b> if the key/data pair already appears in the database.</li> <li><b>MDB_NOOVERWRITE</b> - enter the new key/data pair only if the key does not already appear in the database. The function will return <b>MDB_KEYEXIST</b> if the key already appears in the database, even if the database supports duplicates (<b>MDB_DUPSORT</b>). The <b>data</b> parameter will be set to point to the existing item.</li> <li><b>MDB_RESERVE</b> - reserve space for data of the given size, but don't copy the given data. Instead, return a pointer to the reserved space, which the caller can fill in later - before the next update operation or the transaction ends. This saves an extra memcpy if the data is being generated later. LMDB does nothing else with this memory, the caller is expected to modify all of the space requested. This flag must not be specified if the database was opened with <b>MDB_DUPSORT</b>.</li> <li><b>MDB_APPEND</b> - append the given key/data pair to the end of the database. This option allows fast bulk loading when keys are already known to be in the correct order. Loading unsorted keys with this flag will cause a <b>MDB_KEYEXIST</b> error.</li> <li><b>MDB_APPENDDUP</b> - as above, but for sorted dup data.</li>
</ul> <p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><ul> <li><b>MDB_MAP_FULL</b> - the database is full, see <b>mdb_env_set_mapsize()</b>.</li> <li><b>MDB_TXN_FULL</b> - the transaction has too many dirty pages.</li> <li>EACCES - an attempt was made to write in a read-only transaction.</li> <li>EINVAL - an invalid parameter was specified.</li>
</ul> <h3>THREAD_RET ESECT CALL_CONV mdb_env_copythr (void * arg) [static]</h3>
<p>Dedicated writer thread for compacting copy.</p> <h3>int ESECT mdb_env_cthr_toggle (<b>mdb_copy</b> * my, int adjust) [static]</h3>
<p>Give buffer and/or <b>MDB_EOF</b> to writer thread, await unused buffer.</p>

<p><b>Parameters</b></p>
<p><i>my</i> control structure.
<br/>
<i>adjust</i> (1 to hand off 1 buffer) | (MDB_EOF when ending).</p> <h3>int ESECT mdb_env_cwalk (<b>mdb_copy</b> * my, <b>pgno_t</b> * pg, int flags) [static]</h3>
<p>Depth-first tree traversal for compacting copy.</p>
<p><b>Parameters</b></p>
<p><i>my</i> control structure.
<br/>
<i>pg</i> database root.
<br/>
<i>flags</i> includes <b>F_DUPDATA</b> if it is a sorted-duplicate sub-DB.</p> <h3>int ESECT mdb_env_copyfd1 (<b>MDB_env</b> * env, <b>HANDLE</b> fd) [static]</h3>
<p>Copy environment with compaction.</p> <h3>int ESECT mdb_env_copyfd0 (<b>MDB_env</b> * env, <b>HANDLE</b> fd) [static]</h3>
<p>Copy environment as-is.</p> <h3>int ESECT mdb_env_copy2 (<b>MDB_env</b> * env, const char * path, unsigned int flags)</h3>
<p>Copy an LMDB environment to the specified path, with options. This function may be used to make a backup of an existing environment. No lockfile is created, since it gets recreated at need.</p>
<p><b>Note</b></p>
<p>This call can trigger significant file size growth if run in parallel with write transactions, because it employs a read-only transaction. See long-lived transactions under <b>Caveats</b>.</p>
<p><b>Parameters</b></p>
<p><i>env</i> An environment handle returned by <b>mdb_env_create()</b>. It must have already been opened successfully.
<br/>
<i>path</i> The directory in which the copy will reside. This directory must already exist and be writable but must otherwise be empty.
<br/>
<i>flags</i> Special options for this operation. This parameter must be set to 0 or by bitwise OR'ing together one or more of the values described here.</p><dl> 
<dt>•</dt> 
<dd><b>MDB_CP_COMPACT</b> - Perform compaction while copying: omit free pages and sequentially renumber all pages in output. This option consumes more CPU and runs more slowly than the default. Currently it fails if the environment has suffered a page leak.</dd>
</dl> <p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success.</p> <h3>int ESECT mdb_env_copy (<b>MDB_env</b> * env, const char * path)</h3>
<p>Copy an LMDB environment to the specified path. This function may be used to make a backup of an existing environment. No lockfile is created, since it gets recreated at need.</p>
<p><b>Note</b></p>
<p>This call can trigger significant file size growth if run in parallel with write transactions, because it employs a read-only transaction. See long-lived transactions under <b>Caveats</b>.</p>
<p><b>Parameters</b></p>
<p><i>env</i> An environment handle returned by <b>mdb_env_create()</b>. It must have already been opened successfully.
<br/>
<i>path</i> The directory in which the copy will reside. This directory must already exist and be writable but must otherwise be empty.</p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success.</p> <h3>int ESECT mdb_env_set_flags (<b>MDB_env</b> * env, unsigned int flags, int onoff)</h3>
<p>Set environment flags. This may be used to set some flags in addition to those from <b>mdb_env_open()</b>, or to unset these flags. If several threads change the flags at the same time, the result is undefined.</p>
<p><b>Parameters</b></p>
<p><i>env</i> An environment handle returned by <b>mdb_env_create()</b>
<br/>
<i>flags</i> The flags to change, bitwise OR'ed together
<br/>
<i>onoff</i> A non-zero value sets the flags, zero clears them.</p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><dl> 
<dt>•</dt> 
<dd>EINVAL - an invalid parameter was specified.</dd>
</dl> <h3>int ESECT mdb_env_get_flags (<b>MDB_env</b> * env, unsigned int * flags)</h3>
<p>Get environment flags.</p>
<p><b>Parameters</b></p>
<p><i>env</i> An environment handle returned by <b>mdb_env_create()</b>
<br/>
<i>flags</i> The address of an integer to store the flags</p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><dl> 
<dt>•</dt> 
<dd>EINVAL - an invalid parameter was specified.</dd>
</dl> <h3>int ESECT mdb_env_set_userctx (<b>MDB_env</b> * env, void * ctx)</h3>
<p>Set application information associated with the <b>MDB_env</b>.</p>
<p><b>Parameters</b></p>
<p><i>env</i> An environment handle returned by <b>mdb_env_create()</b>
<br/>
<i>ctx</i> An arbitrary pointer for whatever the application needs.</p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success.</p> <h3>void *ESECT mdb_env_get_userctx (<b>MDB_env</b> * env)</h3>
<p>Get the application information associated with the <b>MDB_env</b>.</p>
<p><b>Parameters</b></p>
<p><i>env</i> An environment handle returned by <b>mdb_env_create()</b></p>
<p><b>Returns</b></p>
<p>The pointer set by <b>mdb_env_set_userctx()</b>.</p> <h3>int ESECT mdb_env_set_assert (<b>MDB_env</b> * env, <b>MDB_assert_func</b> * func)</h3>
<p>Set or reset the assert() callback of the environment. Disabled if liblmdb is built with NDEBUG.</p>
<p><b>Note</b></p>
<p>This hack should become obsolete as lmdb's error handling matures.</p>
<p><b>Parameters</b></p>
<p><i>env</i> An environment handle returned by <b>mdb_env_create()</b>.
<br/>
<i>func</i> An <b>MDB_assert_func</b> function, or 0.</p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success.</p> <h3>int ESECT mdb_env_get_path (<b>MDB_env</b> * env, const char ** path)</h3>
<p>Return the path that was used in <b>mdb_env_open()</b>.</p>
<p><b>Parameters</b></p>
<p><i>env</i> An environment handle returned by <b>mdb_env_create()</b>
<br/>
<i>path</i> Address of a string pointer to contain the path. This is the actual string in the environment, not a copy. It should not be altered in any way.</p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><dl> 
<dt>•</dt> 
<dd>EINVAL - an invalid parameter was specified.</dd>
</dl> <h3>int ESECT mdb_env_get_fd (<b>MDB_env</b> * env, <b>mdb_filehandle_t</b> * fd)</h3>
<p>Return the filedescriptor for the given environment. This function may be called after fork(), so the descriptor can be closed before exec*(). Other LMDB file descriptors have FD_CLOEXEC. (Until LMDB 0.9.18, only the lockfile had that.)</p>

<p><b>Parameters</b></p>
<p><i>env</i> An environment handle returned by <b>mdb_env_create()</b>
<br/>
<i>fd</i> Address of a <b>mdb_filehandle_t</b> to contain the descriptor.</p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><dl> 
<dt>•</dt> 
<dd>EINVAL - an invalid parameter was specified.</dd>
</dl> <h3>int ESECT mdb_stat0 (<b>MDB_env</b> * env, <b>MDB_db</b> * db, <b>MDB_stat</b> * arg) [static]</h3>
<p>Common code for <b>mdb_stat()</b> and <b>mdb_env_stat()</b>.</p>
<p><b>Parameters</b></p>
<p><i>env</i> the environment to operate in.
<br/>
<i>db</i> the <b>MDB_db</b> record containing the stats to return.
<br/>
<i>arg</i> the address of an <b>MDB_stat</b> structure to receive the stats.</p>
<p><b>Returns</b></p>
<p>0, this function always succeeds.</p> <h3>int ESECT mdb_env_stat (<b>MDB_env</b> * env, <b>MDB_stat</b> * stat)</h3>
<p>Return statistics about the LMDB environment.</p>
<p><b>Parameters</b></p>
<p><i>env</i> An environment handle returned by <b>mdb_env_create()</b>
<br/>
<i>stat</i> The address of an <b>MDB_stat</b> structure where the statistics will be copied</p> <h3>int ESECT mdb_env_info (<b>MDB_env</b> * env, <b>MDB_envinfo</b> * stat)</h3>
<p>Return information about the LMDB environment.</p>
<p><b>Parameters</b></p>
<p><i>env</i> An environment handle returned by <b>mdb_env_create()</b>
<br/>
<i>stat</i> The address of an <b>MDB_envinfo</b> structure where the information will be copied</p> <h3>int mdb_dbi_open (<b>MDB_txn</b> * txn, const char * name, unsigned int flags, <b>MDB_dbi</b> * dbi)</h3>
<p>Open a database in the environment. A database handle denotes the name and parameters of a database, independently of whether such a database exists. The database handle may be discarded by calling <b>mdb_dbi_close()</b>. The old database handle is returned if the database was already open. The handle may only be closed once.</p>

<p>The database handle will be private to the current transaction until the transaction is successfully committed. If the transaction is aborted the handle will be closed automatically. After a successful commit the handle will reside in the shared environment, and may be used by other transactions.</p>

<p>This function must not be called from multiple concurrent transactions in the same process. A transaction that uses this function must finish (either commit or abort) before any other transaction in the process may use this function.</p>

<p>To use named databases (with name != NULL), <b>mdb_env_set_maxdbs()</b> must be called before opening the environment. Database names are keys in the unnamed database, and may be read but not written.</p>

<p><b>Parameters</b></p>
<p><i>txn</i> A transaction handle returned by <b>mdb_txn_begin()</b>
<br/>
<i>name</i> The name of the database to open. If only a single database is needed in the environment, this value may be NULL.
<br/>
<i>flags</i> Special options for this database. This parameter must be set to 0 or by bitwise OR'ing together one or more of the values described here.</p><ul> <li><b>MDB_REVERSEKEY</b> Keys are strings to be compared in reverse order, from the end of the strings to the beginning. By default, Keys are treated as strings and compared from beginning to end.</li> <li><b>MDB_DUPSORT</b> Duplicate keys may be used in the database. (Or, from another perspective, keys may have multiple data items, stored in sorted order.) By default keys must be unique and may have only a single data item.</li> <li><b>MDB_INTEGERKEY</b> Keys are binary integers in native byte order, either unsigned int or size_t, and will be sorted as such. The keys must all be of the same size.</li> <li><b>MDB_DUPFIXED</b> This flag may only be used in combination with <b>MDB_DUPSORT</b>. This option tells the library that the data items for this database are all the same size, which allows further optimizations in storage and retrieval. When all data items are the same size, the <b>MDB_GET_MULTIPLE</b>, <b>MDB_NEXT_MULTIPLE</b> and <b>MDB_PREV_MULTIPLE</b> cursor operations may be used to retrieve multiple items at once.</li> <li><b>MDB_INTEGERDUP</b> This option specifies that duplicate data items are binary integers, similar to <b>MDB_INTEGERKEY</b> keys.</li> <li><b>MDB_REVERSEDUP</b> This option specifies that duplicate data items should be compared as strings in reverse order.</li> <li><b>MDB_CREATE</b> Create the named database if it doesn't exist. This option is not allowed in a read-only transaction or a read-only environment.</li>
</ul>
<p><i>dbi</i> Address where the new <b>MDB_dbi</b> handle will be stored</p> <p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><ul> <li><b>MDB_NOTFOUND</b> - the specified database doesn't exist in the environment and <b>MDB_CREATE</b> was not specified.</li> <li><b>MDB_DBS_FULL</b> - too many databases have been opened. See <b>mdb_env_set_maxdbs()</b>.</li>
</ul> <h3>int ESECT mdb_stat (<b>MDB_txn</b> * txn, <b>MDB_dbi</b> dbi, <b>MDB_stat</b> * stat)</h3>
<p>Retrieve statistics for a database.</p>
<p><b>Parameters</b></p>
<p><i>txn</i> A transaction handle returned by <b>mdb_txn_begin()</b>
<br/>
<i>dbi</i> A database handle returned by <b>mdb_dbi_open()</b>
<br/>
<i>stat</i> The address of an <b>MDB_stat</b> structure where the statistics will be copied</p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><dl> 
<dt>•</dt> 
<dd>EINVAL - an invalid parameter was specified.</dd>
</dl> <h3>void mdb_dbi_close (<b>MDB_env</b> * env, <b>MDB_dbi</b> dbi)</h3>
<p>Close a database handle. Normally unnecessary. Use with care: This call is not mutex protected. Handles should only be closed by a single thread, and only if no other threads are going to reference the database handle or one of its cursors any further. Do not close a handle if an existing transaction has modified its database. Doing so can cause misbehavior from database corruption to errors like MDB_BAD_VALSIZE (since the DB name is gone).</p>

<p>Closing a database handle is not necessary, but lets <b>mdb_dbi_open()</b> reuse the handle value. Usually it's better to set a bigger <b>mdb_env_set_maxdbs()</b>, unless that value would be large.</p>

<p><b>Parameters</b></p>
<p><i>env</i> An environment handle returned by <b>mdb_env_create()</b>
<br/>
<i>dbi</i> A database handle returned by <b>mdb_dbi_open()</b></p> <h3>int mdb_dbi_flags (<b>MDB_txn</b> * txn, <b>MDB_dbi</b> dbi, unsigned int * flags)</h3>
<p>Retrieve the DB flags for a database handle.</p>
<p><b>Parameters</b></p>
<p><i>txn</i> A transaction handle returned by <b>mdb_txn_begin()</b>
<br/>
<i>dbi</i> A database handle returned by <b>mdb_dbi_open()</b>
<br/>
<i>flags</i> Address where the flags will be returned.</p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success.</p> <h3>int mdb_drop (<b>MDB_txn</b> * txn, <b>MDB_dbi</b> dbi, int del)</h3>
<p>Empty or delete+close a database. See <b>mdb_dbi_close()</b> for restrictions about closing the DB handle.</p>
<p><b>Parameters</b></p>
<p><i>txn</i> A transaction handle returned by <b>mdb_txn_begin()</b>
<br/>
<i>dbi</i> A database handle returned by <b>mdb_dbi_open()</b>
<br/>
<i>del</i> 0 to empty the DB, 1 to delete it from the environment and close the DB handle.</p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success.</p> <h3>int mdb_set_compare (<b>MDB_txn</b> * txn, <b>MDB_dbi</b> dbi, <b>MDB_cmp_func</b> * cmp)</h3>
<p>Set a custom key comparison function for a database. The comparison function is called whenever it is necessary to compare a key specified by the application with a key currently stored in the database. If no comparison function is specified, and no special key flags were specified with <b>mdb_dbi_open()</b>, the keys are compared lexically, with shorter keys collating before longer keys.</p>
<p><b>Warning</b></p>
<p>This function must be called before any data access functions are used, otherwise data corruption may occur. The same comparison function must be used by every program accessing the database, every time the database is used.</p>
<p><b>Parameters</b></p>
<p><i>txn</i> A transaction handle returned by <b>mdb_txn_begin()</b>
<br/>
<i>dbi</i> A database handle returned by <b>mdb_dbi_open()</b>
<br/>
<i>cmp</i> A <b>MDB_cmp_func</b> function</p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><dl> 
<dt>•</dt> 
<dd>EINVAL - an invalid parameter was specified.</dd>
</dl> <h3>int mdb_set_dupsort (<b>MDB_txn</b> * txn, <b>MDB_dbi</b> dbi, <b>MDB_cmp_func</b> * cmp)</h3>
<p>Set a custom data comparison function for a <b>MDB_DUPSORT</b> database. This comparison function is called whenever it is necessary to compare a data item specified by the application with a data item currently stored in the database. This function only takes effect if the database was opened with the <b>MDB_DUPSORT</b> flag. If no comparison function is specified, and no special key flags were specified with <b>mdb_dbi_open()</b>, the data items are compared lexically, with shorter items collating before longer items.</p>
<p><b>Warning</b></p>
<p>This function must be called before any data access functions are used, otherwise data corruption may occur. The same comparison function must be used by every program accessing the database, every time the database is used.</p>
<p><b>Parameters</b></p>
<p><i>txn</i> A transaction handle returned by <b>mdb_txn_begin()</b>
<br/>
<i>dbi</i> A database handle returned by <b>mdb_dbi_open()</b>
<br/>
<i>cmp</i> A <b>MDB_cmp_func</b> function</p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><dl> 
<dt>•</dt> 
<dd>EINVAL - an invalid parameter was specified.</dd>
</dl> <h3>int mdb_set_relfunc (<b>MDB_txn</b> * txn, <b>MDB_dbi</b> dbi, <b>MDB_rel_func</b> * rel)</h3>
<p>Set a relocation function for a <b>MDB_FIXEDMAP</b> database.</p>
<p><b>Todo</b></p>
<p>The relocation function is called whenever it is necessary to move the data of an item to a different position in the database (e.g. through tree balancing operations, shifts as a result of adds or deletes, etc.). It is intended to allow address/position-dependent data items to be stored in a database in an environment opened with the <b>MDB_FIXEDMAP</b> option. Currently the relocation feature is unimplemented and setting this function has no effect.</p>
<p><b>Parameters</b></p>
<p><i>txn</i> A transaction handle returned by <b>mdb_txn_begin()</b>
<br/>
<i>dbi</i> A database handle returned by <b>mdb_dbi_open()</b>
<br/>
<i>rel</i> A <b>MDB_rel_func</b> function</p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><dl> 
<dt>•</dt> 
<dd>EINVAL - an invalid parameter was specified.</dd>
</dl> <h3>int mdb_set_relctx (<b>MDB_txn</b> * txn, <b>MDB_dbi</b> dbi, void * ctx)</h3>
<p>Set a context pointer for a <b>MDB_FIXEDMAP</b> database's relocation function. See <b>mdb_set_relfunc</b> and <b>MDB_rel_func</b> for more details.</p>
<p><b>Parameters</b></p>
<p><i>txn</i> A transaction handle returned by <b>mdb_txn_begin()</b>
<br/>
<i>dbi</i> A database handle returned by <b>mdb_dbi_open()</b>
<br/>
<i>ctx</i> An arbitrary pointer for whatever the application needs. It will be passed to the callback function set by <b>mdb_set_relfunc</b> as its <b>relctx</b> parameter whenever the callback is invoked.</p>
<p><b>Returns</b></p>
<p>A non-zero error value on failure and 0 on success. Some possible errors are:</p><dl> 
<dt>•</dt> 
<dd>EINVAL - an invalid parameter was specified.</dd>
</dl> <h3>int ESECT mdb_env_get_maxkeysize (<b>MDB_env</b> * env)</h3>
<p>Get the maximum size of keys and <b>MDB_DUPSORT</b> data we can write. Depends on the compile-time constant <b>MDB_MAXKEYSIZE</b>. Default 511. See <b>MDB_val</b>.</p>
<p><b>Parameters</b></p>
<p><i>env</i> An environment handle returned by <b>mdb_env_create()</b></p>
<p><b>Returns</b></p>
<p>The maximum size of a key we can write</p> <h3>int ESECT mdb_reader_list (<b>MDB_env</b> * env, <b>MDB_msg_func</b> * func, void * ctx)</h3>
<p>Dump the entries in the reader lock table.</p>
<p><b>Parameters</b></p>
<p><i>env</i> An environment handle returned by <b>mdb_env_create()</b>
<br/>
<i>func</i> A <b>MDB_msg_func</b> function
<br/>
<i>ctx</i> Anything the message function needs</p>
<p><b>Returns</b></p>
<p>&lt; 0 on failure, &gt;= 0 on success.</p> <h3>int ESECT mdb_pid_insert (MDB_PID_T * ids, MDB_PID_T pid) [static]</h3>
<p>Insert pid into list if not already present. return -1 if already present.</p> <h3>int ESECT mdb_reader_check (<b>MDB_env</b> * env, int * dead)</h3>
<p>Check for stale entries in the reader lock table.</p>
<p><b>Parameters</b></p>
<p><i>env</i> An environment handle returned by <b>mdb_env_create()</b>
<br/>
<i>dead</i> Number of stale slots that were cleared</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero on failure.</p> <h2>Variable Documentation</h2> <h3>char* const mdb_errstr[] [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    &quot;MDB_KEYEXIST: Key/data pair already exists&quot;,
    &quot;MDB_NOTFOUND: No matching key/data pair found&quot;,
    &quot;MDB_PAGE_NOTFOUND: Requested page not found&quot;,
    &quot;MDB_CORRUPTED: Located page was wrong type&quot;,
    &quot;MDB_PANIC: Update of meta page failed or environment had fatal error&quot;,
    &quot;MDB_VERSION_MISMATCH: Database environment version mismatch&quot;,
    &quot;MDB_INVALID: File is not an LMDB file&quot;,
    &quot;MDB_MAP_FULL: Environment mapsize limit reached&quot;,
    &quot;MDB_DBS_FULL: Environment maxdbs limit reached&quot;,
    &quot;MDB_READERS_FULL: Environment maxreaders limit reached&quot;,
    &quot;MDB_TLS_FULL: Thread-local storage keys full - too many environments open&quot;,
    &quot;MDB_TXN_FULL: Transaction has too many dirty pages - transaction too big&quot;,
    &quot;MDB_CURSOR_FULL: Internal error - cursor stack limit reached&quot;,
    &quot;MDB_PAGE_FULL: Internal error - page has no more space&quot;,
    &quot;MDB_MAP_RESIZED: Database contents grew beyond environment mapsize&quot;,
    &quot;MDB_INCOMPATIBLE: Operation and DB incompatible, or DB flags changed&quot;,
    &quot;MDB_BAD_RSLOT: Invalid reuse of reader locktable slot&quot;,
    &quot;MDB_BAD_TXN: Transaction must abort, has a child, or is invalid&quot;,
    &quot;MDB_BAD_VALSIZE: Unsupported size of key/DB name/data, or wrong DUPFIXED size&quot;,
    &quot;MDB_BAD_DBI: The specified DBI handle was closed/changed unexpectedly&quot;,
}</pre>

<p>Table of descriptions for LMDB <b>Return Codes</b></p> <h3>const <b>mdb_nchar_t</b>* const mdb_suffixes[2][2] [static]</h3>
<p><b>Initial value:</b></p>
<pre>= {
    { MDB_NAME(&quot;/data.mdb&quot;), MDB_NAME(&quot;&quot;)      },
    { MDB_NAME(&quot;/lock.mdb&quot;), MDB_NAME(&quot;-lock&quot;) }
}</pre>

<p>Filename suffixes [datafile,lockfile][without,with MDB_NOSUBDIR]</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LMDB from the source code.</p>
