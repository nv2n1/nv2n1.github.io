---
title: "std::filesystem(3)"
name: "std-filesystem"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-filesystem/"
description: "std::filesystem – ISO C++ 2017 namespace for File System library."
---

<p>std::filesystem – ISO C++ 2017 namespace for File System library.</p>
 <h2>SYNOPSIS</h2>
<h3>Classes</h3><p>struct __directory_iterator_proxy Proxy returned by post-increment on directory iterators. class directory_entry The value type used by directory iterators. class directory_iterator Iterator type for traversing the entries in a single directory. class file_status Information about a file's type and permissions. class filesystem_error Exception type thrown by the Filesystem library. class path A filesystem path. class recursive_directory_iterator Iterator type for recursively traversing a directory hierarchy. struct space_info Information about free space on a disk.</p><h3>Typedefs</h3><p>using file_time_type The type used for file timestamps.</p><h3>Enumerations</h3><p>enum class copy_options : unsigned short { none, skip_existing, overwrite_existing, update_existing, recursive, copy_symlinks, skip_symlinks, directories_only, create_symlinks, create_hard_links } Bitmask type controlling effects of filesystem::copy. enum class directory_options : unsigned char { none, follow_directory_symlink, skip_permission_denied } Bitmask type controlling directory iteration. enum class file_type : signed char { none, not_found, regular, directory, symlink, block, character, fifo, socket, unknown } Enumerated type representing the type of a file. enum class perm_options : unsigned { replace, add, remove, nofollow } Bitmask type controlling changes to permissions. enum class perms : unsigned { none, owner_read, owner_write, owner_exec, owner_all, group_read, group_write, group_exec, group_all, others_read, others_write, others_exec, others_all, all, set_uid, set_gid, sticky_bit, mask, unknown } Bitmask type representing file access permissions.</p><h3>Functions</h3><pre><code>path absolute (const path &amp;__p)
path absolute (const path &amp;__p, error_code &amp;__ec)
path canonical (const path &amp;__p)
path canonical (const path &amp;__p, error_code &amp;__ec)
void copy (const path &amp;__from, const path &amp;__to)
void copy (const path &amp;__from, const path &amp;__to, copy_options __options)
void copy (const path &amp;__from, const path &amp;__to, copy_options __options, error_code &amp;)
void copy (const path &amp;__from, const path &amp;__to, error_code &amp;__ec)
bool copy_file (const path &amp;__from, const path &amp;__to)
bool copy_file (const path &amp;__from, const path &amp;__to, copy_options __option)
bool copy_file (const path &amp;__from, const path &amp;__to, copy_options __option, error_code &amp;)
bool copy_file (const path &amp;__from, const path &amp;__to, error_code &amp;__ec)
void copy_symlink (const path &amp;__existing_symlink, const path &amp;__new_symlink)
void copy_symlink (const path &amp;__existing_symlink, const path &amp;__new_symlink, error_code &amp;__ec) noexcept
bool create_directories (const path &amp;__p)
bool create_directories (const path &amp;__p, error_code &amp;__ec)
bool create_directory (const path &amp;__p)
bool create_directory (const path &amp;__p, const path &amp;attributes)
bool create_directory (const path &amp;__p, const path &amp;attributes, error_code &amp;__ec) noexcept
bool create_directory (const path &amp;__p, error_code &amp;__ec) noexcept
void create_directory_symlink (const path &amp;__to, const path &amp;__new_symlink)
void create_directory_symlink (const path &amp;__to, const path &amp;__new_symlink, error_code &amp;__ec) noexcept
void create_hard_link (const path &amp;__to, const path &amp;__new_hard_link)
void create_hard_link (const path &amp;__to, const path &amp;__new_hard_link, error_code &amp;__ec) noexcept
void create_symlink (const path &amp;__to, const path &amp;__new_symlink)
void create_symlink (const path &amp;__to, const path &amp;__new_symlink, error_code &amp;__ec) noexcept
path current_path ()
void current_path (const path &amp;__p)
void current_path (const path &amp;__p, error_code &amp;__ec) noexcept
path current_path (error_code &amp;__ec)
bool equivalent (const path &amp;__p1, const path &amp;__p2)
bool equivalent (const path &amp;__p1, const path &amp;__p2, error_code &amp;__ec) noexcept
bool exists (const path &amp;__p)
bool exists (const path &amp;__p, error_code &amp;__ec) noexcept
bool exists (file_status) noexcept
uintmax_t file_size (const path &amp;)
uintmax_t file_size (const path &amp;, error_code &amp;) noexcept
uintmax_t hard_link_count (const path &amp;)
uintmax_t hard_link_count (const path &amp;, error_code &amp;) noexcept
size_t hash_value (const path &amp;__p) noexcept
bool is_block_file (const path &amp;__p)
bool is_block_file (const path &amp;__p, error_code &amp;__ec) noexcept
bool is_block_file (file_status __s) noexcept
bool is_character_file (const path &amp;__p)
bool is_character_file (const path &amp;__p, error_code &amp;__ec) noexcept
bool is_character_file (file_status __s) noexcept
bool is_directory (const path &amp;__p)
bool is_directory (const path &amp;__p, error_code &amp;__ec) noexcept
bool is_directory (file_status __s) noexcept
bool is_empty (const path &amp;__p)
bool is_empty (const path &amp;__p, error_code &amp;__ec)
bool is_fifo (const path &amp;__p)
bool is_fifo (const path &amp;__p, error_code &amp;__ec) noexcept
bool is_fifo (file_status __s) noexcept
bool is_other (const path &amp;__p)
bool is_other (const path &amp;__p, error_code &amp;__ec) noexcept
bool is_other (file_status) noexcept
bool is_regular_file (const path &amp;__p)
bool is_regular_file (const path &amp;__p, error_code &amp;__ec) noexcept
bool is_regular_file (file_status) noexcept
bool is_socket (const path &amp;__p)
bool is_socket (const path &amp;__p, error_code &amp;__ec) noexcept
bool is_socket (file_status __s) noexcept
bool is_symlink (const path &amp;__p)
bool is_symlink (const path &amp;__p, error_code &amp;__ec) noexcept
bool is_symlink (file_status) noexcept
file_time_type last_write_time (const path &amp;)
file_time_type last_write_time (const path &amp;, error_code &amp;) noexcept
void last_write_time (const path &amp;__p, file_time_type __new_time)
void last_write_time (const path &amp;__p, file_time_type __new_time, error_code &amp;__ec) noexcept
copy_options &amp; operator&amp;= (copy_options &amp;__x, copy_options __y) noexcept
constexpr copy_options operator^ (copy_options __x, copy_options __y) noexcept
copy_options &amp; operator^= (copy_options &amp;__x, copy_options __y) noexcept
constexpr copy_options operator| (copy_options __x, copy_options __y) noexcept
copy_options &amp; operator|= (copy_options &amp;__x, copy_options __y) noexcept
constexpr copy_options operator~ (copy_options __x) noexcept
void permissions (const path &amp;, perms, perm_options, error_code &amp;) noexcept
void permissions (const path &amp;__p, perms __prms, error_code &amp;__ec) noexcept
void permissions (const path &amp;__p, perms __prms, perm_options __opts=perm_options::replace)
path proximate (const path &amp;__p, const path &amp;__base, error_code &amp;__ec)
path proximate (const path &amp;__p, const path &amp;__base=current_path())
path proximate (const path &amp;__p, error_code &amp;__ec)
path read_symlink (const path &amp;__p)
path read_symlink (const path &amp;__p, error_code &amp;__ec)
path relative (const path &amp;__p, const path &amp;__base, error_code &amp;__ec)
path relative (const path &amp;__p, const path &amp;__base=current_path())
path relative (const path &amp;__p, error_code &amp;__ec)
bool remove (const path &amp;, error_code &amp;) noexcept
bool remove (const path &amp;__p)
uintmax_t remove_all (const path &amp;)
uintmax_t remove_all (const path &amp;, error_code &amp;)
void rename (const path &amp;__from, const path &amp;__to)
void rename (const path &amp;__from, const path &amp;__to, error_code &amp;__ec) noexcept
void resize_file (const path &amp;__p, uintmax_t __size)
void resize_file (const path &amp;__p, uintmax_t __size, error_code &amp;__ec) noexcept
space_info space (const path &amp;__p)
space_info space (const path &amp;__p, error_code &amp;__ec) noexcept
file_status status (const path &amp;)
file_status status (const path &amp;, error_code &amp;) noexcept
bool status_known (file_status) noexcept
void swap (path &amp;__lhs, path &amp;__rhs) noexcept
file_status symlink_status (const path &amp;)
file_status symlink_status (const path &amp;, error_code &amp;) noexcept
path temp_directory_path ()
path temp_directory_path (error_code &amp;__ec)
template&lt;typename _InputIterator, typename _Require = __detail::_Path2&lt;_InputIterator&gt;, typename _CharT = __detail::__value_type_is_char_or_char8_t&lt;_InputIterator&gt;&gt; path u8path (_InputIterator __first, _InputIterator __last)
template&lt;typename _Source, typename _Require = __detail::_Path&lt;_Source&gt;, typename _CharT = __detail::__value_type_is_char_or_char8_t&lt;_Source&gt;&gt; path u8path (const _Source &amp;__source)
path weakly_canonical (const path &amp;__p)
path weakly_canonical (const path &amp;__p, error_code &amp;__ec)</code></pre><p>constexpr perms operator| (perms __x, perms __y) noexcept constexpr perms operator^ (perms __x, perms __y) noexcept constexpr perms operator~ (perms __x) noexcept perms &amp; operator&amp;= (perms &amp;__x, perms __y) noexcept perms &amp; operator|= (perms &amp;__x, perms __y) noexcept perms &amp; operator^= (perms &amp;__x, perms __y) noexcept</p><p>constexpr perm_options operator| (perm_options __x, perm_options __y) noexcept constexpr perm_options operator^ (perm_options __x, perm_options __y) noexcept constexpr perm_options operator~ (perm_options __x) noexcept perm_options &amp; operator&amp;= (perm_options &amp;__x, perm_options __y) noexcept perm_options &amp; operator|= (perm_options &amp;__x, perm_options __y) noexcept perm_options &amp; operator^= (perm_options &amp;__x, perm_options __y) noexcept</p><p>constexpr directory_options operator| (directory_options __x, directory_options __y) noexcept constexpr directory_options operator^ (directory_options __x, directory_options __y) noexcept constexpr directory_options operator~ (directory_options __x) noexcept directory_options &amp; operator&amp;= (directory_options &amp;__x, directory_options __y) noexcept directory_options &amp; operator|= (directory_options &amp;__x, directory_options __y) noexcept directory_options &amp; operator^= (directory_options &amp;__x, directory_options __y) noexcept</p><h2>Detailed Description</h2>
<p>ISO C++ 2017 namespace for File System library.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
