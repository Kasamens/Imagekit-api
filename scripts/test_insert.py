import asyncio
from app.db import create_db_and_tables, async_session_maker, Post

async def main():
    await create_db_and_tables()
    async with async_session_maker() as session:
        new = Post(caption='test', url='test', file_type='test', file_name='test')
        session.add(new)
        await session.commit()
        await session.refresh(new)
        print('Inserted:', new.id)
        print('created_at:', new.created_at)

if __name__ == '__main__':
    asyncio.run(main())
