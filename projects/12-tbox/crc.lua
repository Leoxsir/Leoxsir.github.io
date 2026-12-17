local M = {}
function M.crc8(s)
    local c=0
    for i=1,#s do c=c~s:byte(i); for _=1,8 do c=((c<<1)~((c&128)~=0 and 7 or 0))&255 end end
    return c
end
local crc_table={}
for i=0,255 do
    local c=i
    for _=1,8 do c=(c>>1)~((c&1)==1 and 0xedb88320 or 0) end
    crc_table[i]=c
end
function M.crc32(s,c)
    c=(c or 0)~0xffffffff
    for i=1,#s do c=(c>>8)~crc_table[(c~s:byte(i))&255] end
    return (c~0xffffffff)&0xffffffff
end
return M
